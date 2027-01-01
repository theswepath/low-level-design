# The SWE Path

Short video lessons with code you can run: low-level design in Java, Python and Go, then DSA patterns in Python, Java and C++.

Watch on YouTube: [@theswepath](https://www.youtube.com/@theswepath)

| # | Lesson | Real-life examples |
|---|---|---|
| 1 | [Composition vs. Inheritance](lessons/001-composition-vs-inheritance) | [API checks, online checkout, coffee shop](lessons/001-composition-vs-inheritance/examples) |

Coming next: [the low-level design plan](docs/LLD_PLAN.md), with design patterns, [backend basics](docs/BACKEND_PLAN.md) and 27 interview questions, then [the DSA plan](docs/DSA_PLAN.md).

Found a mistake, or stuck on an exercise? Open an issue.

## How this repository is organized

| Folder | What it does |
|---|---|
| `lessons/` | Code and tests for each lesson, with run instructions |
| `episodes/` | The script and slides for each video |
| `pipeline/` | Tests the lesson and renders the video |
| `publisher/` | Private approval page and the YouTube publishing job |
| `infra/` | One-time Google Cloud and YouTube setup, run by the owner |
| `docs/` | Setup guide, channel plan and the daily task prompt |

How an episode is made: Claude writes the lesson and its tests, renders the video, and sends it to the owner, who reviews it and posts it.

`publisher/`, `infra/` and the workflow are an optional approval and upload system that is not in use.

Check the publishing rules: `python3 -m unittest discover -s publisher/tests`

Fonts: Archivo, Caveat and JetBrains Mono (SIL Open Font License, in `pipeline/fonts/`). Voice: an AI copy of the channel owner's own voice, made with Chatterbox (MIT); the recording isn't in this repository. Speech check: Whisper (MIT) through sherpa-onnx (Apache 2.0).
