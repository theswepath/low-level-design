#!/usr/bin/env python3
"""The narrator: an AI copy of the channel owner's own voice, made with Chatterbox (MIT).

render.py starts this inside .cache/voice-env and talks to it in JSON lines:
  {"text": "...", "seed": 1, "out": "/path/a.wav"}  ->  {"ok": true}

The owner's recording stays private. It is never committed: each session copies it from
the owner's Google Drive to .cache/voice-recording.m4a. channel.json says which part to use.
Chatterbox adds an inaudible watermark that marks the sound as AI-made. Leave it on.
"""
import json, os, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def sample(conf: dict) -> Path:
    """Clean up the chosen part of the recording: lift it, and shorten the long pauses."""
    import numpy as np, soundfile as sf
    src, out = ROOT / conf["recording"], ROOT / ".cache" / "voice-sample.wav"
    a = subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", str(conf["from"]), "-to", str(conf["to"]), "-i", str(src), "-ac", "1",
         "-ar", "24000", "-af", "highpass=f=70,volume=14dB,alimiter=limit=0.9", "-f", "f32le", "-"],
        check=True, capture_output=True).stdout
    a, hop, keep, run = np.frombuffer(a, "float32"), 240, [], 0
    for k in range(0, len(a) - hop, hop):
        run = run + 1 if np.sqrt(np.mean(a[k:k + hop] ** 2)) < 0.006 else 0
        if run <= 32:
            keep.append(a[k:k + hop])
    a = np.concatenate(keep)
    sf.write(out, np.clip(a * 0.09 / np.sqrt(np.mean(a[np.abs(a) > 0.01] ** 2)), -0.95, 0.95), 24000)
    return out


def main():
    talk = os.fdopen(os.dup(1), "w")  # the model prints to stdout, so keep a clean line to render.py
    os.dup2(2, 1)
    conf = json.loads((ROOT / "channel.json").read_text())["voice"]
    import soundfile as sf, torch
    from chatterbox.tts import ChatterboxTTS
    torch.set_num_threads(os.cpu_count() or 2)
    tts = ChatterboxTTS.from_pretrained("cpu")
    tts.prepare_conditionals(str(sample(conf)), exaggeration=conf["exaggeration"])
    print(json.dumps({"ready": True}), file=talk, flush=True)
    for line in sys.stdin:
        r = json.loads(line)
        torch.manual_seed(r["seed"])
        a = tts.generate(r["text"], exaggeration=conf["exaggeration"], cfg_weight=conf["cfg_weight"])
        sf.write(r["out"], a.squeeze().numpy(), tts.sr)
        print(json.dumps({"ok": True}), file=talk, flush=True)


if __name__ == "__main__":
    main()
