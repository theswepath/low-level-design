import hashlib, json, struct, sys, tempfile, threading, unittest
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import app as webapp, core, youtube  # noqa: E402
from stores import LocalStore  # noqa: E402

ME = "me@example.com"
ON = core.Settings(ME, "UC1", publish_enabled=True, api_project_audited=True)
NOON = datetime(2027, 1, 5, 17, 0, tzinfo=timezone.utc)  # 12:00 Eastern


def mp4(seconds):
    mvhd = struct.pack(">I4s", 108, b"mvhd") + struct.pack(">IIIII", 0, 0, 0, 1000, seconds * 1000) + bytes(80)
    return struct.pack(">I4s", 16, b"ftyp") + b"isom\0\0\0\0" + struct.pack(">I4s", 8 + len(mvhd), b"moov") + mvhd


class FakeYouTube:
    def __init__(self):
        self.videos, self.sent, self.privacy, self.crash = {}, 0, "public", None

    def channel_id(self): return "UC1"
    def find_by_tag(self, tag): return next((i for i, v in self.videos.items() if tag in v["tags"]), None)

    def start_upload(self, m, size):
        self.meta = m
        if self.crash == "before": raise ConnectionError
        return "https://upload/1"

    def send(self, session, data):
        if self.crash == "expired": return None
        done = next((i for i, v in self.videos.items() if v["session"] == session), None)
        if done: return done
        if self.crash == "during": raise ConnectionError
        self.sent += 1
        i = f"vid{self.sent}"
        self.videos[i] = {"session": session, "tags": self.meta["tags"], "data": data, "title": self.meta["title"]}
        if self.crash == "after": raise ConnectionError
        return i

    def set_thumbnail(self, v, jpg): self.videos[v]["thumb"] = jpg
    def status(self, v): return {"privacyStatus": self.privacy, "uploadStatus": "uploaded"}


class Base(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.dir = Path(t.name)
        self.bundles, self.state, self.yt = LocalStore(self.dir / "b"), LocalStore(self.dir / "s"), FakeYouTube()

    def bundle(self, ep="001", seconds=200, dry=False, passed=True, title="T"):
        meta = {"title": title, "description": "D", "tags": ["java", f"lesson-{ep}"], "categoryId": "27",
                "defaultLanguage": "en", "privacyStatus": "public", "selfDeclaredMadeForKids": False,
                "containsSyntheticMedia": False}
        f = {"video.mp4": mp4(seconds), "thumbnail.jpg": b"jpg", "metadata.json": json.dumps(meta).encode(),
             "captions.srt": b"1", "checks.json": json.dumps(
                 {"passed": passed, "duration_seconds": seconds, "checks": {"java_tests": passed}}).encode()}
        man = json.dumps({"episode": ep, "dry_run": dry, "files": {
            k: {"sha256": hashlib.sha256(v).hexdigest(), "size": len(v)} for k, v in f.items()}}).encode()
        i = hashlib.sha256(man).hexdigest()
        for k, v in {**f, "manifest.json": man}.items():
            self.bundles.create(f"{i}/{k}", v)
        return i

    def approve(self, i, who=ME, at=NOON): return core.decide(self.state, self.bundles, i, "approved", who, ON, at)
    def publish(self, i, s=ON, now=NOON): return core.publish(self.state, self.bundles, self.yt, i, s, now)

    def refused(self, i, text, **k):
        n = self.yt.sent
        with self.assertRaisesRegex(core.Refused, text):
            self.publish(i, **k)
        self.assertEqual(self.yt.sent, n)


class Rules(Base):
    def test_approved_video_uploads_exact_bytes(self):
        i = self.bundle(); self.approve(i)
        self.assertEqual(self.publish(i)["status"], "PUBLISHED")
        self.assertEqual(self.yt.videos["vid1"]["data"], mp4(200))
        self.assertEqual(self.yt.videos["vid1"]["thumb"], b"jpg")

    def test_no_decision(self): self.refused(self.bundle(), "not approved")

    def test_rejected_is_final(self):
        i = self.bundle(); core.decide(self.state, self.bundles, i, "rejected", ME, ON)
        self.refused(i, "rejected")
        with self.assertRaises(core.Refused): self.approve(i)

    def test_any_changed_file_blocks_upload(self):
        for name in sorted(core.FILES | {"manifest.json"}):
            with self.subTest(name):
                i = self.bundle(title=name); self.approve(i)
                self.bundles.put(f"{i}/{name}", self.bundles.get(f"{i}/{name}") + b" ")
                self.refused(i, "changed")

    def test_edited_version_needs_its_own_approval(self):
        self.approve(self.bundle()); self.refused(self.bundle(title="Edited"), "not approved")

    def test_wrong_account(self):
        i = self.bundle()
        with self.assertRaises(core.Refused): self.approve(i, "other@example.com")
        self.state.create(f"decisions/{i}.json", json.dumps(
            {"bundle": i, "decision": "approved", "by": "other@example.com", "at": NOON.isoformat()}).encode())
        self.refused(i, "wrong account")

    def test_failed_checks_cannot_be_approved(self):
        for k in ({"passed": False}, {"seconds": 179}, {"seconds": 301}):
            with self.subTest(k), self.assertRaises(core.Refused): self.approve(self.bundle(**k))

    def test_dry_run_switch_and_audit(self):
        d = self.bundle(dry=True); self.approve(d); self.refused(d, "dry-run")
        i = self.bundle(); self.approve(i)
        self.refused(i, "switched off", s=core.Settings(ME, "UC1", False, True))
        self.refused(i, "audit", s=core.Settings(ME, "UC1", True, False))
        self.refused(i, "different channel", s=core.Settings(ME, "UC2", True, True))

    def test_running_twice_uploads_once(self):
        i = self.bundle(); self.approve(i)
        self.assertEqual(self.publish(i), self.publish(i)); self.assertEqual(self.yt.sent, 1)

    def test_crashes_never_duplicate(self):
        for n, crash in enumerate(("before", "during", "after"), 1):
            with self.subTest(crash):
                self.yt = FakeYouTube(); self.yt.crash = crash
                day = NOON + timedelta(days=n)
                i = self.bundle(ep=f"{n:03}"); self.approve(i)
                with self.assertRaises(ConnectionError): self.publish(i, now=day)
                self.yt.crash = None
                self.refused(i, "45 minutes", now=day + timedelta(minutes=5))
                self.assertEqual(self.publish(i, now=day + timedelta(hours=1))["status"], "PUBLISHED")
                self.assertEqual(self.yt.sent, 1)

    def test_unknown_result_stops_for_a_person(self):
        i = self.bundle(); self.approve(i); self.yt.crash = "expired"; self.refused(i, "MANUAL CHECK")

    def test_one_per_eastern_day(self):
        a, b = self.bundle("001"), self.bundle("002"); self.approve(a); self.approve(b)
        self.publish(a, now=datetime(2027, 1, 6, 3, 0, tzinfo=timezone.utc))        # Jan 5, 10 pm Eastern
        self.refused(b, "already published today", now=datetime(2027, 1, 6, 4, 0, tzinfo=timezone.utc))  # 11 pm
        self.refused(b, "midnight", now=datetime(2027, 1, 6, 4, 30, tzinfo=timezone.utc))
        self.assertEqual(self.publish(b, now=datetime(2027, 1, 6, 5, 30, tzinfo=timezone.utc))["status"], "PUBLISHED")

    def test_two_versions_of_one_episode(self):
        a, b = self.bundle(title="A"), self.bundle(title="B"); self.approve(a); self.approve(b); self.publish(a)
        self.refused(b, "another version", now=NOON + timedelta(days=1))

    def test_episode_already_on_channel(self):
        i = self.bundle(); self.approve(i); self.yt.videos["x"] = {"tags": ["lesson-001"], "session": ""}
        self.refused(i, "already has a video")

    def test_private_upload_is_not_called_published(self):
        i = self.bundle(); self.approve(i); self.yt.privacy = "private"
        self.assertEqual(self.publish(i)["status"], "UPLOADED_BUT_NOT_PUBLIC")

    def test_job_publishes_one_and_defers_the_next(self):
        a, b = self.bundle("001"), self.bundle("002"); self.approve(a); self.approve(b, at=NOON + timedelta(minutes=1)); self.bundle("003")
        r = core.run_next(self.state, self.bundles, self.yt, ON, NOON + timedelta(minutes=5))
        self.assertEqual([x["status"] for x in r], ["PUBLISHED", "NOT_UPLOADED"]); self.assertEqual(self.yt.sent, 1)


class Page(Base):
    def setUp(self):
        super().setUp(); self.started = []
        app = webapp.make_app(self.bundles, self.state, ON, who=lambda r: r.headers.get("X-Test-User"),
                              publish=lambda: self.started.append(1))
        self.c, self.ok = app.test_client(), {"X-Test-User": ME, "Origin": "http://localhost"}

    def test_opening_links_never_approves(self):
        i = self.bundle()
        for u in ("/", f"/review/{i}", f"/media/{i}/video.mp4"):
            self.assertEqual(self.c.get(u, headers=self.ok).status_code, 200)
        self.assertEqual(self.c.get(f"/decide/{i}?decision=approved", headers=self.ok).status_code, 405)
        self.assertIsNone(core.decision(self.state, i)); self.assertEqual(self.started, [])

    def test_signed_out_other_user_and_forged_form(self):
        i = self.bundle(); d = {"decision": "approved"}
        for h, code in (({"Origin": "http://localhost"}, 403), ({"X-Test-User": "x@y.z", "Origin": "http://localhost"}, 403),
                        ({"X-Test-User": ME, "Origin": "https://evil.example"}, 403), ({"X-Test-User": ME}, 403)):
            self.assertEqual(self.c.post(f"/decide/{i}", data=d, headers=h).status_code, code)
        self.assertEqual(self.c.get(f"/media/{i}/video.mp4").status_code, 403)
        self.assertIsNone(core.decision(self.state, i))

    def test_real_sign_in_check_rejects_missing_token(self):
        c = webapp.make_app(self.bundles, self.state, ON).test_client()
        self.assertEqual(c.get("/").status_code, 401)
        self.assertEqual(c.get("/", headers={"X-Goog-Authenticated-User-Email": "accounts.google.com:" + ME}).status_code, 401)

    def test_approve_starts_job_once_and_reject_does_not(self):
        i, j = self.bundle("001"), self.bundle("002")
        for _ in range(2): self.c.post(f"/decide/{i}", data={"decision": "approved"}, headers=self.ok)
        self.c.post(f"/decide/{j}", data={"decision": "rejected"}, headers=self.ok)
        self.assertEqual(self.started, [1])
        self.assertEqual(self.c.post(f"/retry/{j}", headers=self.ok).status_code, 409)

    def test_video_seeking(self):
        i = self.bundle(); r = self.c.get(f"/media/{i}/video.mp4", headers={**self.ok, "Range": "bytes=4-7"})
        self.assertEqual((r.status_code, r.data), (206, b"ftyp"))
        self.assertEqual(self.c.get(f"/media/{i}/manifest.json", headers=self.ok).status_code, 404)


class ResumableUpload(unittest.TestCase):
    def test_client_continues_after_a_dropped_connection(self):
        got, calls = bytearray(), []

        class H(BaseHTTPRequestHandler):
            def log_message(self, *a): pass

            def do_PUT(self):
                rng, body = self.headers["Content-Range"], self.rfile.read(int(self.headers.get("Content-Length", 0)))
                calls.append(rng)
                if rng.startswith("bytes */"):
                    self.send_response(308)
                    if got: self.send_header("Range", f"bytes=0-{len(got) - 1}")
                elif not got:
                    got.extend(body[:400]); self.send_response(503)
                else:
                    got.extend(body); self.send_response(200)
                out = b'{"id":"abc"}'; self.send_header("Content-Length", str(len(out))); self.end_headers(); self.wfile.write(out)
        s = HTTPServer(("127.0.0.1", 0), H); threading.Thread(target=s.serve_forever, daemon=True).start()
        self.addCleanup(s.shutdown)
        yt = youtube.YouTube.__new__(youtube.YouTube); yt.h = {}
        data = bytes(range(250)) * 4
        self.assertEqual(yt.send(f"http://127.0.0.1:{s.server_port}/u", data), "abc")
        self.assertEqual(bytes(got), data); self.assertEqual(calls[-1], "bytes 400-999/1000")


if __name__ == "__main__":
    unittest.main()
