"""The rules that decide whether a video may be uploaded. No network code lives here.

Every rule fails closed: anything missing, unexpected or changed means no upload.
"""
import hashlib, json, re, struct
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

EASTERN = ZoneInfo("America/New_York")
FILES = {"video.mp4", "thumbnail.jpg", "metadata.json", "captions.srt", "checks.json"}
META_KEYS = {"title", "description", "tags", "categoryId", "defaultLanguage", "privacyStatus",
             "selfDeclaredMadeForKids", "containsSyntheticMedia"}
LEASE = timedelta(minutes=45)  # longer than the job's own 30-minute limit


class Refused(Exception):
    """Nothing was uploaded, for the reason given."""


@dataclass(frozen=True)
class Settings:
    approver: str
    channel_id: str
    publish_enabled: bool = False
    api_project_audited: bool = False


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def valid_id(bundle: str) -> str:
    if not re.fullmatch(r"[0-9a-f]{64}", bundle or ""):
        raise Refused("not a bundle ID")
    return bundle


def mp4_seconds(data: bytes) -> float:
    """Read the runtime from the file itself instead of trusting checks.json."""
    def boxes(start, end):
        while start + 8 <= end:
            size, kind = struct.unpack(">I4s", data[start:start + 8])
            head = 8
            if size == 1:
                size, head = struct.unpack(">Q", data[start + 8:start + 16])[0], 16
            elif size == 0:
                size = end - start
            if size < head or start + size > end:
                return
            yield kind, start + head, start + size
            start += size
    for kind, a, b in boxes(0, len(data)):
        if kind == b"moov":
            for k, x, _ in boxes(a, b):
                if k == b"mvhd":
                    if data[x] == 1:
                        scale, length = struct.unpack(">IQ", data[x + 20:x + 32])
                    else:
                        scale, length = struct.unpack(">II", data[x + 12:x + 20])
                    return length / scale
    raise Refused("could not read the video's runtime")


def summary(bundles, bundle: str) -> dict:
    """Episode and title for the list page, without reading the video."""
    raw, meta = bundles.get(f"{valid_id(bundle)}/manifest.json"), bundles.get(f"{bundle}/metadata.json")
    if raw is None or meta is None or digest(raw) != bundle:
        raise Refused("manifest is missing or was changed")
    man = json.loads(raw)
    if man["files"]["metadata.json"]["sha256"] != digest(meta):
        raise Refused("metadata was changed")
    return {"episode": man["episode"], "title": json.loads(meta)["title"]}


def load_bundle(bundles, bundle: str) -> dict:
    """Read every file once, check it against the bundle ID, and return those same bytes."""
    valid_id(bundle)
    raw = bundles.get(f"{bundle}/manifest.json")
    if raw is None or digest(raw) != bundle:
        raise Refused("manifest is missing or was changed")
    man = json.loads(raw)
    if set(man["files"]) != FILES:
        raise Refused("manifest lists unexpected files")
    files = {}
    for name, want in man["files"].items():
        data = bundles.get(f"{bundle}/{name}")
        if data is None or len(data) != want["size"] or digest(data) != want["sha256"]:
            raise Refused(f"{name} is missing or was changed")
        files[name] = data
    if not re.fullmatch(r"\d{3}", man.get("episode", "")):
        raise Refused("bad episode number")
    return {"id": bundle, "episode": man["episode"], "dry_run": man.get("dry_run", True), "files": files,
            "metadata": json.loads(files["metadata.json"]), "checks": json.loads(files["checks.json"])}


def check_quality(b: dict):
    c = b["checks"]
    if c.get("passed") is not True or not c.get("checks") or not all(v is True for v in c["checks"].values()):
        raise Refused("a quality check failed")
    if not 180 <= mp4_seconds(b["files"]["video.mp4"]) <= 300:
        raise Refused("runtime is not between 3:00 and 5:00")
    if set(b["metadata"]) != META_KEYS or b["metadata"]["privacyStatus"] != "public":
        raise Refused("metadata has unexpected fields")


def decision(state, bundle: str):
    raw = state.get(f"decisions/{valid_id(bundle)}.json")
    return json.loads(raw) if raw else None


def decide(state, bundles, bundle: str, verdict: str, email: str, settings: Settings, now=None) -> dict:
    """Record one final decision. The store refuses to overwrite it."""
    if verdict not in ("approved", "rejected"):
        raise Refused("unknown decision")
    if not email or email.lower() != settings.approver.lower():
        raise Refused("this account may not decide")
    b = load_bundle(bundles, bundle)
    if verdict == "approved":
        check_quality(b)
    d = {"bundle": bundle, "decision": verdict, "by": email.lower(),
         "at": (now or datetime.now(timezone.utc)).isoformat()}
    if not state.create(f"decisions/{bundle}.json", json.dumps(d).encode()):
        raise Refused("a decision was already recorded for this version")
    return d


def result(state, bundle: str):
    raw = state.get(f"results/{valid_id(bundle)}.json")
    return json.loads(raw) if raw else None


def attempts(state, bundle):
    return [json.loads(state.get(n)) for n in sorted(state.list(f"uploads/{bundle}/attempt-"))]


def publish(state, bundles, youtube, bundle: str, settings: Settings, now=None) -> dict:
    """Upload one approved bundle at most once. Safe to call again after any failure."""
    now = now or datetime.now(timezone.utc)
    d = decision(state, bundle)
    if not d:
        raise Refused("not approved")
    if d["decision"] != "approved" or d["bundle"] != bundle or d["by"] != settings.approver.lower():
        raise Refused("rejected, or approved by the wrong account")
    done = result(state, bundle)
    if done and done["status"] == "PUBLISHED":
        return done
    b = load_bundle(bundles, bundle)
    check_quality(b)
    if b["dry_run"]:
        raise Refused("this is a dry-run video and can never be uploaded")
    if not settings.publish_enabled:
        raise Refused("publishing is switched off")
    if not settings.api_project_audited:
        raise Refused("the YouTube API project has not passed Google's audit, so an upload would be locked private")
    if youtube.channel_id() != settings.channel_id:
        raise Refused("the YouTube sign-in belongs to a different channel")

    # An episode can be published in one version only.
    me = json.dumps({"bundle": bundle}).encode()
    claim = f"episodes/{b['episode']}.json"
    if not state.create(claim, me) and json.loads(state.get(claim))["bundle"] != bundle:
        raise Refused(f"another version of episode {b['episode']} already has the publishing slot")

    tag = f"lesson-{b['episode']}"
    if tag not in b["metadata"]["tags"]:
        raise Refused("metadata is missing its lesson tag")
    if done:
        video = done["video_id"]
    else:
        # One video per Eastern day. A resumed upload also needs today's slot.
        local = now.astimezone(EASTERN)
        if (local.hour, local.minute) >= (23, 15):
            raise Refused("too close to midnight Eastern; try again after midnight")
        day = f"days/{local.date()}.json"
        if not state.create(day, me) and json.loads(state.get(day))["bundle"] != bundle:
            raise Refused("a video was already published today (Eastern); try again tomorrow")

        # One execution at a time.
        prev = attempts(state, bundle)
        if prev and now - datetime.fromisoformat(prev[-1]["at"]) < LEASE:
            raise Refused("another publishing run started less than 45 minutes ago; try again later")
        lock = json.dumps({"at": now.isoformat()}).encode()
        if not state.create(f"uploads/{bundle}/attempt-{len(prev) + 1:03}.json", lock):
            raise Refused("another publishing run just started")

        data, link = b["files"]["video.mp4"], f"uploads/{bundle}/session"
        if state.get(link) is None:
            if youtube.find_by_tag(tag):
                raise Refused(f"the channel already has a video for episode {b['episode']}")
            # Save the upload link before sending any video, so a retry continues the same upload.
            state.create(link, youtube.start_upload(b["metadata"], len(data)).encode())
        video = youtube.send(state.get(link).decode(), data) or youtube.find_by_tag(tag)
        if not video:
            # The link expired and we can't prove that no video was created.
            raise Refused("NEEDS A MANUAL CHECK: an earlier upload stopped and its result is unknown")
    r = {"bundle": bundle, "video_id": video, "at": now.isoformat(), "status": "UPLOADED"}
    state.put(f"results/{bundle}.json", json.dumps(r).encode())
    try:
        youtube.set_thumbnail(video, b["files"]["thumbnail.jpg"])
        r["thumbnail"] = "set"
    except Exception as e:  # the video is up; report this and let a retry fix it
        r["thumbnail"] = f"failed: {type(e).__name__}"
    st = youtube.status(video)
    r["youtube"] = st
    if st.get("privacyStatus") != "public" or st.get("uploadStatus") in ("failed", "rejected", "deleted"):
        r["status"] = "UPLOADED_BUT_NOT_PUBLIC"
    elif r["thumbnail"] != "set":
        r["status"] = "PUBLIC_BUT_THUMBNAIL_FAILED"
    else:
        r["status"] = "PUBLISHED"
    state.put(f"results/{bundle}.json", json.dumps(r).encode())
    return r


def run_next(state, bundles, youtube, settings: Settings, now=None) -> list[dict]:
    """What the job runs: go through approved, unfinished bundles in order of approval."""
    todo = [json.loads(state.get(n)) for n in state.list("decisions/")]
    todo = sorted((d for d in todo if d["decision"] == "approved"), key=lambda d: d["at"])
    out = []
    for d in todo:
        r = result(state, d["bundle"])
        if r and r["status"] in ("PUBLISHED", "UPLOADED_BUT_NOT_PUBLIC"):
            continue
        try:
            out.append(publish(state, bundles, youtube, d["bundle"], settings, now))
            state.put(f"notes/{d['bundle']}.json", b'{"note": ""}')
        except Refused as e:
            out.append({"bundle": d["bundle"], "status": "NOT_UPLOADED", "reason": str(e)})
            state.put(f"notes/{d['bundle']}.json", json.dumps({"note": str(e)}).encode())
        except Exception as e:  # network or YouTube error: record it and stop; a later run continues safely
            note = f"error during publishing ({type(e).__name__}); try again in 45 minutes"
            out.append({"bundle": d["bundle"], "status": "ERROR", "reason": note})
            state.put(f"notes/{d['bundle']}.json", json.dumps({"note": note}).encode())
            break
    return out
