"""Private review page. It records decisions; it has no YouTube credentials."""
import json
import os
from urllib.parse import urlparse

from flask import Flask, Response, abort, redirect, render_template, request

import core

CHUNK = 8 * 1024 * 1024
TYPES = {"video.mp4": "video/mp4", "thumbnail.jpg": "image/jpeg"}


def iap_email(req):
    """Verify Google's signature on the signed-in user, not just the plain email header."""
    from google.auth.transport import requests as gr
    from google.oauth2 import id_token
    token = req.headers.get("X-Goog-IAP-JWT-Assertion", "")
    info = id_token.verify_token(token, gr.Request(), audience=os.environ["IAP_AUDIENCE"],
                                 certs_url="https://www.gstatic.com/iap/verify/public_key")
    if info.get("iss") != "https://cloud.google.com/iap":
        raise ValueError("wrong issuer")
    return info["email"]


def start_job():
    import google.auth
    from google.auth.transport.requests import AuthorizedSession
    creds, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
    AuthorizedSession(creds).post(f"https://run.googleapis.com/v2/{os.environ['PUBLISH_JOB']}:run", json={},
                                  timeout=30).raise_for_status()


def make_app(bundles, state, settings, who=iap_email, publish=start_job):
    app = Flask(__name__)

    @app.before_request
    def gate():
        try:
            email = who(request)
        except Exception:
            abort(401)
        if not email or email.lower() != settings.approver.lower():
            abort(403)
        request.approver = email
        if request.method == "POST":  # only this page's own buttons may decide
            origin = request.headers.get("Origin", "")
            if not origin or urlparse(origin).netloc != request.host:
                abort(403)

    @app.after_request
    def headers(r):
        r.headers.update({"Cache-Control": "private, no-store", "X-Frame-Options": "DENY",
                          "X-Robots-Tag": "noindex", "Referrer-Policy": "same-origin",
                          "Content-Security-Policy": "default-src 'self'; style-src 'unsafe-inline'; "
                                                     "frame-ancestors 'none'; form-action 'self'"})
        return r

    @app.get("/")
    def home():
        rows = []
        for n in bundles.list(""):
            if n.endswith("/manifest.json"):
                i = n.split("/")[0]
                try:
                    b = core.summary(bundles, i)
                except core.Refused:
                    continue
                rows.append((b["episode"], b["title"], i, (core.decision(state, i) or {}).get("decision", "waiting")))
        return render_template("home.html", rows=sorted(rows, reverse=True))

    @app.get("/review/<bundle>")
    def review(bundle):
        try:
            b = core.load_bundle(bundles, bundle)
        except core.Refused as e:
            return f"Not available: {e}", 404
        note = state.get(f"notes/{bundle}.json")
        return render_template("review.html", b=b, m=b["metadata"], d=core.decision(state, bundle),
                               r=core.result(state, bundle), note=json.loads(note)["note"] if note else "",
                               message=request.args.get("m") == "kept" and "A decision was already recorded." or "")

    @app.get("/media/<bundle>/<name>")
    def media(bundle, name):
        try:
            core.valid_id(bundle)
        except core.Refused:
            abort(404)
        size = bundles.size(f"{bundle}/{name}") if name in TYPES else None
        if size is None:
            abort(404)
        key, rng = f"{bundle}/{name}", request.headers.get("Range", "")
        h = {"Content-Type": TYPES[name], "Accept-Ranges": "bytes"}
        if request.args.get("download"):
            h["Content-Disposition"] = f'attachment; filename="{name}"'
        if rng.startswith("bytes=") and "," not in rng:
            a, _, z = rng[6:].partition("-")
            try:
                start = int(a) if a else max(0, size - int(z))
                end = min(int(z) if a and z else size - 1, size - 1)
            except ValueError:
                abort(416)
            if start > end:
                abort(416)
            end = min(end, start + CHUNK - 1)
            h["Content-Range"] = f"bytes {start}-{end}/{size}"
            return Response(bundles.get(key, start, end), 206, h)

        def stream():
            for s in range(0, size, CHUNK):
                yield bundles.get(key, s, min(s + CHUNK, size) - 1)
        return Response(stream(), 200, h)

    @app.post("/decide/<bundle>")
    def decide(bundle):
        verdict = request.form.get("decision")
        try:
            core.decide(state, bundles, bundle, verdict, request.approver, settings)
        except core.Refused as e:
            if "already" in str(e):
                return redirect(f"/review/{bundle}?m=kept", 303)
            return f"Not recorded: {e}", 409
        if verdict == "approved":
            try:
                publish()
            except Exception:
                app.logger.exception("could not start the publishing job")
        return redirect(f"/review/{bundle}", 303)

    @app.post("/retry/<bundle>")
    def retry(bundle):
        d = core.decision(state, bundle)
        if not d or d["decision"] != "approved":
            abort(409)
        publish()
        return redirect(f"/review/{bundle}", 303)

    return app


def production():
    from job import settings
    from stores import GcsStore
    return make_app(GcsStore(os.environ["BUNDLE_BUCKET"]), GcsStore(os.environ["STATE_BUCKET"]), settings())
