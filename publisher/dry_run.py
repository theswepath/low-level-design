#!/usr/bin/env python3
"""Open the review page on your own computer with a fake YouTube. Nothing can reach the real one.

  python3 publisher/dry_run.py build    then open http://localhost:8080
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import app, core  # noqa: E402
from stores import LocalStore  # noqa: E402


class NoYouTube:
    def __getattr__(self, name):
        raise RuntimeError("dry run: YouTube is not connected")


if __name__ == "__main__":
    s = core.Settings("dry-run@localhost", "none", publish_enabled=True, api_project_audited=True)
    bundles, state = LocalStore(sys.argv[1]), LocalStore(Path(sys.argv[1]).parent / ".cache/dry-run-state")
    job = lambda: print(core.run_next(state, bundles, NoYouTube(), s), flush=True)  # noqa: E731
    app.make_app(bundles, state, s, who=lambda r: s.approver, publish=job).run("127.0.0.1", 8080)
