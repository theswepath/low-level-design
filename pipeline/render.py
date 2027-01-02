#!/usr/bin/env python3
"""Turn episodes/NNN/episode.json into a review bundle.

  python3 pipeline/render.py 001 --out build          full render
  python3 pipeline/render.py 001 --stills build/look  one PNG per beat, no audio
  python3 pipeline/render.py 001 --out build --dry-run  bundle that can never be published

A bundle is video.mp4, thumbnail.jpg, metadata.json, captions.srt, checks.json and
manifest.json. The bundle's ID is the SHA-256 of manifest.json, which lists the SHA-256
of every other file. Approval covers that ID, so changing any byte needs a new approval.
"""
import argparse, hashlib, json, math, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / "pipeline"
sys.path.insert(0, str(HERE))
import run_lesson  # noqa: E402

FPS = 30
GAP, BEAT_GAP, SCENE_GAP, QUESTION_GAP = 0.25, 0.38, 0.65, 0.60  # short: long gaps make the voice stop and start
# Shortest and longest video in seconds, and the thumbnail label, for each kind of lesson in curriculum.json.
KINDS = {
    "foundation": (300, 450, "DESIGN BASICS", "#ffc547"),
    "pattern": (330, 480, "DESIGN PATTERNS", "#74e2b3"),
    "concurrency": (390, 540, "CONCURRENCY", "#ff8570"),
    "interview-method": (450, 660, "INTERVIEWS", "#8fc7ff"),
    "interview": (450, 780, "INTERVIEW QUESTION", "#8fc7ff"),
    "backend": (330, 540, "BACKEND BASICS", "#ffc547"),
    "dsa-pattern": (330, 540, "DSA PATTERNS", "#74e2b3"),
    "dsa-question": (270, 480, "DSA QUESTION", "#8fc7ff"),
}
MAX_CAPTION = 100


class Rejected(SystemExit):
    pass


def region(path: Path, name: str) -> list[str]:
    out, on = [], False
    for line in path.read_text().splitlines():
        m = re.search(r"\bregion: ([\w-]+)", line)
        if m:
            on = m.group(1) == name
        elif re.search(r"\bendregion\b", line):
            on = False
        elif on:
            out.append(line.rstrip().replace("\t", "    "))
    while out and not out[-1]:
        out.pop()
    if not out:
        raise Rejected(f"region {name} not found in {path}")
    pad = min(len(l) - len(l.lstrip()) for l in out if l)
    return [l[pad:] for l in out]


def lesson_info(ep_id: str) -> dict:
    """What curriculum.json says about a lesson, with its limits and its thumbnail label."""
    x = next(c for c in json.loads((ROOT / "curriculum.json").read_text()) if c["id"] == ep_id)
    low, high, label, color = KINDS[("dsa-" if x["series"] == "DSA" else "") + x["kind"]]
    name = x["concept"] + (f" Part {x['part']}" if x.get("parts") else "")
    return {"shortest": low, "longest": high, "label": f"{label}  {int(ep_id):02}", "color": color, "name": name}


def two_lines(name: str) -> list[str]:
    """Break a topic name near its middle."""
    w = name.split()
    cuts = [[" ".join(w[:k]), " ".join(w[k:])] for k in range(1, len(w))]
    return min(cuts, key=lambda c: max(map(len, c))) if len(name) > 14 and cuts else [name]


def load(ep_id: str) -> tuple[dict, Path]:
    if not re.fullmatch(r"\d{3}", ep_id):
        raise Rejected("episode id must be three digits")
    ep = json.loads((ROOT / "episodes" / ep_id / "episode.json").read_text())
    lesson = (ROOT / ep["lesson"]).resolve()
    if ep["id"] != ep_id or ROOT / "lessons" not in lesson.parents:
        raise Rejected("episode id or lesson path is wrong")
    for s in ep["scenes"]:
        if s["type"] == "code":  # always the tested file, never retyped code
            f = (lesson / s["file"]).resolve()
            if lesson not in f.parents:
                raise Rejected("code file outside the lesson")
            s["code"] = region(f, s["region"])
        if s["type"] == "terminal":
            f = (lesson / s.get("output", "expected_output.txt")).resolve()  # always output that was checked
            if lesson not in f.parents or f.name != "expected_output.txt":
                raise Rejected("a terminal scene shows an expected_output.txt from the lesson")
            s["output"] = f.read_text().splitlines()
        if s["type"] == "end":
            after = lesson_info(f"{int(ep_id) + 1:03}")
            s["next"] = {"label": after["label"], "color": after["color"], "topic": s.get("topic") or two_lines(after["name"])}
        for b in s["beats"]:
            b["say"] = [x if isinstance(x, dict) else {"text": x} for x in b["say"]]
            for x in b["say"]:
                if len(x["text"]) > MAX_CAPTION:
                    raise Rejected(f"caption over {MAX_CAPTION} characters: {x['text']}")
    info = lesson_info(ep_id)
    ep["thumbnail"] |= {"label": info["label"], "color": info["color"]}
    return ep, lesson


def units(ep):
    """One unit per spoken sentence: (scene index, scene, beat, sentence, silence after it)."""
    k = 0
    for i, s in enumerate(ep["scenes"]):
        for bi, b in enumerate(s["beats"]):
            for si, x in enumerate(b["say"]):
                last_s, last_b = si == len(b["say"]) - 1, bi == len(s["beats"]) - 1
                gap = SCENE_GAP if last_s and last_b else BEAT_GAP if last_s else GAP
                if x["text"].rstrip("”\"").endswith("?"):  # give people a moment to think
                    gap = max(gap, QUESTION_GAP)
                k += 1
                gap += 0.07 * math.sin(k * 2.4)  # people never pause for exactly the same time
                yield i, s, b, x, float(x.get("pause", gap))


def browser(p):
    exe = os.environ.get("CHROME") or shutil.which("google-chrome")
    return p.chromium.launch(executable_path=exe, args=["--no-sandbox"])


class Stage:
    """Draws slides in a browser and puts the talking host on top."""
    BUST = (56, 884)

    def __init__(self, br, ep):
        v = ep.get("vertical", False)
        self.size = (1080, 1920) if v else (1920, 1080)
        self.big, self.at = ((793, 719), (130, 1201)) if v else ((862, 782), (969, 140))
        self.pg = br.new_page(viewport={"width": self.size[0], "height": self.size[1]})
        self.pg.goto((HERE / "slide.html").as_uri())
        if v:
            self.pg.evaluate("vertical()")
        self.pg.evaluate("Promise.all([...document.fonts].map(f=>f.load()))")
        self.hp = br.new_page(viewport={"width": 900, "height": 800})
        self.hp.goto((HERE / "host.html").as_uri())
        self.chapters = list(dict.fromkeys(s["chapter"] for s in ep["scenes"]))
        self.sprites = {}

    def slide(self, s, b, prev, text, t):
        clean = lambda d, *no: {k: v for k, v in d.items() if k not in no} if d else None  # noqa: E731
        return self.pg.evaluate("([s,b,q,c,i,n,t])=>draw(s,b,q,c,i,n,t)", [
            clean(s, "beats"), clean(b, "say"), clean(prev, "say"), text,
            self.chapters.index(s["chapter"]), len(self.chapters), t])

    def check(self, s):
        return self.pg.evaluate("s=>check(s)", {k: v for k, v in s.items() if k != "beats"})

    def shot(self):
        import cv2, numpy as np
        raw = np.frombuffer(self.pg.screenshot(type="jpeg", quality=94), "uint8")
        return cv2.cvtColor(cv2.imdecode(raw, cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)

    def sprite(self, big, pose, mood, mouth, blink):
        import cv2, numpy as np
        key = (big, pose, mood, mouth, blink)
        if key not in self.sprites:
            w, h = self.big if big else (196, 196)
            self.hp.evaluate("([o,b,w,h])=>host(o,b,w,h)", [
                {"pose": pose, "mood": mood, "mouth": mouth, "blink": blink}, big, w, h])
            raw = self.hp.screenshot(omit_background=True, clip={"x": 0, "y": 0, "width": w, "height": h})
            im = cv2.cvtColor(cv2.imdecode(np.frombuffer(raw, "uint8"), cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA)
            im = im.astype("float32")
            im[..., :3] *= im[..., 3:] / 255  # so that edges stay clean when the picture is rotated
            self.sprites[key] = im
        return self.sprites[key]

    def with_host(self, frame, s, b, mouth, blink, sec, since):
        """sec drives the idle sway; since is the time since this beat began, for the small hop."""
        import cv2
        big = s.get("host") == "big"
        im = self.sprite(big, b.get("pose", "rest") if big else "rest", b.get("mood", "happy"), mouth, blink)
        h, w = im.shape[:2]
        amp = 1.0 if big else 0.35
        hop = math.sin(math.pi * since / 0.3) * 13 * amp if since < 0.3 else 0
        lift = math.sin(sec * 2.1) * 3 * amp - hop + 4 * amp
        m = cv2.getRotationMatrix2D((w / 2, h), math.sin(sec * 1.15) * 0.9, 1.0)
        m[1, 2] += lift
        im = cv2.warpAffine(im, m, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
        x, y = self.at if big else self.BUST
        out = frame.copy()
        part = out[y:y + h, x:x + w].astype("float32")
        out[y:y + h, x:x + w] = (part * (1 - im[..., 3:] / 255) + im[..., :3]).clip(0, 255).astype("uint8")
        return out


def beats(us):
    """Group sentence numbers by beat: (scene, beat, previous beat in the scene, [unit numbers])."""
    out = []
    for n, (i, s, b, _, _) in enumerate(us):
        if out and out[-1][1] is b:
            out[-1][3].append(n)
        else:
            out.append((s, b, out[-1][1] if out and out[-1][0] is s else None, [n]))
    return out


def layout(ep, us, folder: Path, stills=False):
    """Check that everything fits when each beat has finished moving. Optionally save pictures."""
    from playwright.sync_api import sync_playwright
    import cv2
    problems = []
    with sync_playwright() as p:
        br = browser(p)
        st = Stage(br, ep)
        for s, b, prev, ns in beats(us):
            for n in ns:
                st.slide(s, b, prev, us[n][3]["text"], 1000)
                problems += [f"scene {us[n][0] + 1}, “{us[n][3]['text'][:40]}”: {t}" for t in st.check(s)]
            if stills:
                f = st.with_host(st.shot(), s, b, 2, 0, 0, 9)
                cv2.imwrite(str(folder / f"{ns[-1]:03}.png"), cv2.cvtColor(f, cv2.COLOR_RGB2BGR))
        if not ep.get("vertical"):
            pg = br.new_page(viewport={"width": 1280, "height": 720})
            pg.goto((HERE / "thumb.html").as_uri())
            pg.evaluate("Promise.all([...document.fonts].map(f=>f.load()))")
            if pg.evaluate("t=>draw(t)", ep["thumbnail"]):
                problems.append("thumbnail text does not fit")
            pg.screenshot(path=str(folder / "thumbnail.jpg"), type="jpeg", quality=92)
        br.close()
    if problems:
        raise Rejected("layout problems:\n" + "\n".join(problems))


def mouths(wav: Path, frames: int) -> list[int]:
    """Mouth shape for each frame, from how loud the voice is at that moment."""
    import numpy as np, soundfile as sf
    a, sr = sf.read(wav, dtype="float32")
    step = sr / FPS
    e = np.array([np.sqrt(np.mean(a[int(k * step):int((k + 1) * step)] ** 2) + 1e-12) for k in range(frames)])
    e = e / (np.percentile(e[e > 0.005], 90) + 1e-9)
    shape = np.digitize(e, [0.10, 0.38, 0.75])
    for k in range(1, frames):  # hold each shape for two frames so the mouth doesn't flicker
        if k % 2:
            shape[k] = shape[k - 1]
    return [int(x) for x in shape]


def film(ep, us, lengths, wav: Path, out: Path):
    from playwright.sync_api import sync_playwright
    counts = [round(d * FPS) for d in lengths]
    mouth = mouths(wav, sum(counts))
    enc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920" if ep.get("vertical") else "1920x1080", "-r", str(FPS),
         "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264",
         "-preset", "veryfast", "-crf", "18", "-color_primaries", "bt709", "-color_trc", "bt709",
         "-colorspace", "bt709", str(out)], stdin=subprocess.PIPE)
    frame = 0
    with sync_playwright() as p:
        br = browser(p)
        st = Stage(br, ep)
        for s, b, prev, ns in beats(us):
            total = sum(counts[n] for n in ns) / FPS
            b["_total"] = total  # the thinking bar runs out exactly when the beat ends
            start, moving = frame, st.slide(s, b, prev, us[ns[0]][3]["text"], 1000)
            if moving > total + 0.01:
                raise Rejected(f"movement ({moving:.1f}s) outlasts the words ({total:.1f}s): {us[ns[0]][3]['text']}")
            for n in ns:
                still = None
                for _ in range(counts[n]):
                    t = (frame - start) / FPS
                    if still is None or t <= moving + 1 / FPS:
                        st.slide(s, b, prev, us[n][3]["text"], t)
                        still = st.shot()
                    blink = int(frame % 101 < 4 or frame % 263 in (120, 121, 122))
                    enc.stdin.write(st.with_host(still, s, b, mouth[frame], blink, frame / FPS, t).tobytes())
                    frame += 1
        br.close()
    enc.stdin.close()
    if enc.wait():
        raise Rejected("video encoding failed")


def speech_runs(us, size):
    """Group neighbouring sentences that are spoken in one go, so the tune carries across them."""
    runs = []
    for n, (i, s, b, x, _) in enumerate(us):
        key, cost = (i, b.get("speed", 1.0)), size(x)
        if runs and runs[-1]["key"] == key and runs[-1]["cost"] + cost <= 240:
            runs[-1]["ns"].append(n)
            runs[-1]["cost"] += cost
        else:
            runs.append({"key": key, "ns": [n], "cost": cost})
    return runs


def cut_points(a, sr, weights):
    """Find the silence between each pair of sentences in one recording. None if unsure."""
    import numpy as np
    hop = sr // 100
    e = np.array([np.sqrt(np.mean(a[k:k + hop] ** 2)) for k in range(0, len(a) - hop, hop)])
    quiet, gaps, k = e < 0.012, [], 0
    while k < len(quiet):
        j = k
        while j < len(quiet) and quiet[j]:
            j += 1
        if j - k >= 8 and k > 0 and j < len(quiet):
            gaps.append((k * hop, j * hop))
        k = max(j, k + 1)
    need = len(weights) - 1
    if len(gaps) < need:
        return None
    marks = np.cumsum(weights)[:-1] / sum(weights) * len(a)
    best = {-1: (0.0, [])}  # last gap used -> (score, chosen gaps)
    for m in marks:
        nxt = {}
        for g, (x, y) in enumerate(gaps):
            score = min((y - x) / sr, 0.6) * 4 - abs((x + y) / 2 - m) / sr * 1.5
            options = [(v[0] + score, v[1] + [g]) for last, v in best.items() if last < g]
            if options:
                nxt[g] = max(options)
        best = nxt
        if not best:
            return None
    return [gaps[g] for g in max(best.values())[1]]


class Listener:
    """Speech recognition, used to prove that each clip says what its caption says."""
    NUM = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen "
           "sixteen seventeen eighteen nineteen twenty").split()

    def __init__(self):
        import sherpa_onnx
        d = Path(os.environ.get("ASR_DIR", ROOT / ".cache/asr/sherpa-onnx-whisper-base.en"))
        self.r = sherpa_onnx.OfflineRecognizer.from_whisper(
            encoder=str(d / "base.en-encoder.int8.onnx"), decoder=str(d / "base.en-decoder.int8.onnx"),
            tokens=str(d / "base.en-tokens.txt"), num_threads=2)

    def words(self, t):
        t = re.sub(r"[^a-z0-9 ]", "", t.lower().replace("-", " ").replace("…", " "))
        t = " ".join(self.NUM[int(w)] if w.isdigit() and int(w) <= 20 else w for w in t.split())
        return re.sub(r"\b(whats app)\b", "whatsapp", t)

    def match(self, a, sr, text) -> float:
        import difflib
        import numpy as np
        x = np.concatenate([np.zeros(sr // 5), a, np.zeros(sr // 2)]).astype("float32")
        t = np.arange(0, len(x) - 1, sr / 16000)
        smooth = np.convolve(x, np.array([.25, .5, .25], "float32"), "same")
        st = self.r.create_stream()
        st.accept_waveform(16000, np.interp(t, np.arange(len(x)), smooth).astype("float32"))
        self.r.decode_stream(st)
        # Compare letters, so "power strip" and "powerstrip" count as the same.
        want, got = (self.words(k).replace(" ", "") for k in (text, st.result.text))
        return difflib.SequenceMatcher(None, want, got, autojunk=False).ratio()


class Narrator:
    """The owner's AI voice. Runs in its own environment; see voice.py."""

    def __init__(self):
        self.conf = json.loads((ROOT / "channel.json").read_text())["voice"]
        rec = ROOT / self.conf["recording"]
        if not rec.exists():
            raise Rejected(f"the voice recording is missing: copy it from Google Drive to {self.conf['recording']}")
        self.key = [sha(rec), {k: v for k, v in self.conf.items() if k not in ("pace", "recording")}]
        self.job = None

    def say(self, text: str, seed: int):
        import soundfile as sf
        key = hashlib.sha256(json.dumps([text, seed, self.key], sort_keys=True).encode()).hexdigest()
        f = ROOT / ".cache/voice" / f"{key}.wav"  # so a small script edit doesn't re-record everything
        if not f.exists():
            f.parent.mkdir(parents=True, exist_ok=True)
            if not self.job:
                self.job = subprocess.Popen([ROOT / ".cache/voice-env/bin/python", HERE / "voice.py"], text=True,
                                            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
                self.answer("ready")
            part = f.with_suffix(".part.wav")
            print(json.dumps({"text": text, "seed": seed, "out": str(part)}), file=self.job.stdin, flush=True)
            self.answer("ok")
            part.rename(f)
        return sf.read(f, dtype="float32")[0]

    def close(self):  # the model needs several GB, so let it go before drawing starts
        if self.job:
            self.job.stdin.close()
            self.job.wait()

    def answer(self, want):
        line = self.job.stdout.readline()
        if not line or not json.loads(line).get(want):
            raise Rejected("the voice stopped working; run pipeline/voice.py by hand to see why")


def narrate(ep, us, wav: Path) -> list[float]:
    import numpy as np, soundfile as sf
    voice, sr = Narrator(), 24000
    said = lambda x: x.get("speak", x["text"])  # noqa: E731
    size = lambda x: len(said(x)) + 1  # noqa: E731

    def trim(a):
        loud = np.flatnonzero(np.abs(a) > 0.01)
        if not len(loud):
            raise Rejected("silent narration")
        return a[max(0, loud[0] - 960): loud[-1] + 1920]

    def speak(text, speed, seed):
        a = trim(voice.say(text, seed))
        a = a * 0.09 / np.sqrt(np.mean(a[np.abs(a) > 0.01] ** 2))  # every take equally loud
        p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-",
                            "-af", f"atempo={voice.conf['pace'] * speed:.3f}", "-f", "f32le", "-"],
                           input=a.astype("float32").tobytes(), capture_output=True, check=True)
        return trim(np.clip(np.frombuffer(p.stdout, "float32"), -0.95, 0.95))

    def perform(ns, speed):
        """Speak sentences together. If a take is wrong, try another, then two shorter runs."""
        xs = [us[n][3] for n in ns]
        if len(ns) == 1:
            solo.append(ns[0])
            best = (0, None)
            for seed in range(1, 6):
                a = speak(said(xs[0]), speed, seed)
                per = len(a) / sr / size(xs[0])  # seconds for each letter: catches mumbling and repeats
                heard = ear.match(a, sr, xs[0]["text"]) * (1 if 0.035 < per < 0.13 else 0.5)
                best = max(best, (heard, seed))
                if heard > 0.9:
                    return [a]
            if best[0] < 0.75:
                raise Rejected(f"the voice says something else ({best[0]:.2f}): {xs[0]['text']}")
            return [speak(said(xs[0]), speed, best[1])]
        for seed in (1, 2):
            a, w = speak(" ".join(said(x) for x in xs), speed, seed), [size(x) for x in xs]
            cuts = cut_points(a, sr, w)
            if cuts:
                edges = [0] + [(x + y) // 2 for x, y in cuts] + [len(a)]
                parts = [trim(a[p:q]) for p, q in zip(edges, edges[1:])]
                # Compare with the usual length for that many letters, allowing for short, punchy sentences.
                fair = [(k + 6) * len(a) / (sum(w) + 6 * len(w)) for k in w]
                if (all(0.5 < len(q) / f < 1.7 for q, f in zip(parts, fair))
                        and all(ear.match(q, sr, x["text"]) > 0.88 for q, x in zip(parts, xs))):
                    return parts
        h = len(ns) // 2
        return perform(ns[:h], speed) + perform(ns[h:], speed)

    ear, clips, solo = Listener(), {}, []
    for run in speech_runs(us, size):
        parts = perform(run["ns"], run["key"][1])
        clips.update(zip(run["ns"], parts))
        print(f"voice: {len(clips)} of {len(us)} sentences", file=sys.stderr, flush=True)
    voice.close()
    print(f"{len(us) - len(solo)} of {len(us)} sentences spoken in longer runs", file=sys.stderr)
    out, lengths = [], []
    for n, (_, _, _, _, gap) in enumerate(us):
        a = clips[n].copy()
        f = min(len(a) // 4, 360)
        a[:f] *= np.linspace(0, 1, f, dtype="float32")
        a[-f:] *= np.linspace(1, 0, f, dtype="float32")
        frames = math.ceil((len(a) / sr + gap) * FPS)  # whole frames keep sound and picture together
        out.append(np.pad(a, (0, round(frames * sr / FPS) - len(a))))
        lengths.append(frames / FPS)
    sf.write(wav, np.concatenate(out), sr)
    return lengths


def ff(*args):
    p = subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], capture_output=True, text=True)
    if p.returncode:
        raise Rejected("ffmpeg failed: " + p.stderr[-1500:])


def join(silent: Path, wav: Path, out: Path):
    ff("-i", silent, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
       "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000", "-c:a", "aac", "-b:a", "160k",
       "-movflags", "+faststart", out)


def probe(video: Path) -> dict:
    j = json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", video]))
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    a = next(s for s in j["streams"] if s["codec_type"] == "audio")
    return {"duration": float(j["format"]["duration"]), "video": float(v["duration"]),
            "audio": float(a["duration"]), "size": [v["width"], v["height"]]}


def stamp(t, srt=False):
    if srt:
        ms = round(t * 1000)
        return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"
    return f"{int(t) // 60}:{int(t) % 60:02}"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def shorts(ep_id: str, out: Path, stills=None):
    """Render the vertical clips in episodes/NNN/shorts.json for YouTube Shorts and Instagram Reels."""
    spec = json.loads((ROOT / "episodes" / ep_id / "shorts.json").read_text())
    made = []
    for clip in spec["clips"]:
        ep = {**spec, **clip, "vertical": True}
        for s in ep["scenes"]:
            if s.get("host") != "big" or s["type"] != "diagram":
                raise Rejected("vertical clips use diagram scenes with the big host")
            for b in s["beats"]:
                b["say"] = [x if isinstance(x, dict) else {"text": x} for x in b["say"]]
        us = list(units(ep))
        if stills:
            d = stills / clip["name"]
            d.mkdir(parents=True, exist_ok=True)
            layout(ep, us, d, stills=True)
            continue
        with tempfile.TemporaryDirectory() as t:
            work = Path(t)
            layout(ep, us, work)
            lengths = narrate(ep, us, work / "v.wav")
            film(ep, us, lengths, work / "v.wav", work / "s.mp4")
            f = work / "done.mp4"
            join(work / "s.mp4", work / "v.wav", f)
            info = probe(f)
            if info["size"] != [1080, 1920] or not 15 <= info["duration"] <= 90 or abs(info["video"] - info["audio"]) > 0.2:
                raise Rejected(f"clip {clip['name']} failed its checks: {info}")
            out.mkdir(parents=True, exist_ok=True)
            shutil.copy(f, out / f"{clip['name']}.mp4")
            made.append({"clip": clip["name"], "seconds": round(info["duration"], 1)})
    print(json.dumps(made, indent=2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--voice-only", type=Path, help="write just the narration to this .wav")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--shorts", action="store_true", help="render the vertical clips instead")
    a = ap.parse_args()
    if a.shorts:
        shorts(a.episode, a.out, a.stills)
        return
    ep, lesson = load(a.episode)
    us = list(units(ep))
    if a.stills:
        a.stills.mkdir(parents=True, exist_ok=True)
        layout(ep, us, a.stills, stills=True)
        print("stills saved in", a.stills)
        return
    if a.voice_only:
        print(f"{sum(narrate(ep, us, a.voice_only)):.1f} seconds")
        return
    config = json.loads((ROOT / "channel.json").read_text())
    if not config["repo_url"] and not a.dry_run:
        raise Rejected("set repo_url in channel.json, or use --dry-run")
    tests = run_lesson.run(lesson)
    if not tests["ok"]:
        raise Rejected("lesson tests failed:\n" + json.dumps(tests, indent=2))
    with tempfile.TemporaryDirectory() as t:
        work = Path(t)
        b = work / "bundle"
        b.mkdir()
        layout(ep, us, work)
        lengths = narrate(ep, us, work / "voice.wav")
        film(ep, us, lengths, work / "voice.wav", work / "silent.mp4")
        join(work / "silent.mp4", work / "voice.wav", b / "video.mp4")
        shutil.copy(work / "thumbnail.jpg", b / "thumbnail.jpg")

        srt, chapters, at = [], [], 0.0
        for n, ((_, s, _, x, gap), d) in enumerate(zip(us, lengths)):
            if not chapters or chapters[-1][1] != s["chapter"]:
                chapters.append((at, s["chapter"]))
            srt.append(f"{n + 1}\n{stamp(at, True)} --> {stamp(at + d - gap / 2, True)}\n{x['text']}\n")
            at += d
        (b / "captions.srt").write_text("\n".join(srt))

        m = dict(ep["metadata"])
        # Link to the exact commit that was tested and filmed.
        code_url = (f"{config['repo_url']}/tree/{os.environ.get('GITHUB_SHA', 'main')}/{ep['lesson']}"
                    if config["repo_url"] else "(code link is added once the repository exists)")
        m["description"] = (m["description"]
                            .replace("{{CHAPTERS}}", "\n".join(f"{stamp(t)} {c}" for t, c in chapters))
                            .replace("{{CODE_URL}}", code_url))
        m["tags"] = m["tags"] + [f"lesson-{ep['id']}"]  # lets a retry recognise an earlier upload
        (b / "metadata.json").write_text(json.dumps(m, indent=2, ensure_ascii=False))

        info = probe(b / "video.mp4")
        limits = lesson_info(ep["id"])
        ends = [t for t, _ in chapters[1:]] + [info["duration"]]
        checks = {
            "runtime_fits_the_plan": limits["shortest"] <= info["duration"] <= limits["longest"],
            "landscape_1080p": info["size"] == [1920, 1080],
            "sound_and_picture_match": abs(info["video"] - info["audio"]) < 0.2,
            "captions_cover_video": abs(at - info["duration"]) < 0.3,
            **{f"{k}_tests": v["ok"] for k, v in tests["languages"].items()},
            "chapters_valid": len(chapters) >= 3 and chapters[0][0] == 0
                              and all(e - t >= 10 for (t, _), e in zip(chapters, ends)),
            "title_ok": 0 < len(m["title"]) <= 100 and not re.search("[<>]", m["title"]),
            "description_ok": len(m["description"].encode()) <= 5000
                              and not re.search(r"[<>]|\{\{", m["description"]),
            "code_link_ok": a.dry_run or code_url in m["description"],
            "tags_ok": sum(len(x) + 3 for x in m["tags"]) <= 500,
            "thumbnail_under_2mb": (b / "thumbnail.jpg").stat().st_size <= 2_000_000,
        }
        (b / "checks.json").write_text(json.dumps(
            {"passed": all(checks.values()), "duration_seconds": round(info["duration"], 2), "checks": checks,
             "tests_passed": {k: v["tests_passed"] for k, v in tests["languages"].items()}}, indent=2))
        names = ["video.mp4", "thumbnail.jpg", "metadata.json", "captions.srt", "checks.json"]
        manifest = json.dumps({"version": 1, "episode": ep["id"], "dry_run": a.dry_run,
                               "commit": os.environ.get("GITHUB_SHA", "local"),
                               "files": {n: {"sha256": sha(b / n), "size": (b / n).stat().st_size} for n in names}},
                              sort_keys=True, indent=2)
        (b / "manifest.json").write_text(manifest)
        bundle_id = sha(b / "manifest.json")
        if not all(checks.values()):
            keep = ROOT / "build" / "failed"
            shutil.rmtree(keep, ignore_errors=True)
            shutil.copytree(b, keep)
            raise Rejected("checks failed: " + ", ".join(k for k, v in checks.items() if not v)
                           + f" (runtime {info['duration']:.1f}s); see build/failed")
        dest = a.out / bundle_id
        if not dest.exists():
            shutil.copytree(b, dest)
        print(json.dumps({"bundle": bundle_id, "episode": ep["id"], "seconds": round(info["duration"], 2),
                          "chapters": [f"{stamp(t)} {c}" for t, c in chapters], "path": str(dest)}, indent=2))


if __name__ == "__main__":
    main()
