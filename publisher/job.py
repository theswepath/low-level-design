"""Cloud Run job. The only place the YouTube credentials are available."""
import json, os

from core import Settings, run_next
from stores import GcsStore
from youtube import YouTube


class LazyYouTube:
    """Sign in to YouTube only if a bundle gets past every other check."""
    def __getattr__(self, name):
        yt = YouTube(json.loads(os.environ["YOUTUBE_OAUTH"]))
        self.__dict__.update({k: getattr(yt, k) for k in
                              ("channel_id", "find_by_tag", "start_upload", "send", "set_thumbnail", "status")})
        return self.__dict__[name]


def settings():
    on = lambda k: os.environ.get(k, "").lower() == "true"  # noqa: E731
    return Settings(os.environ["APPROVER_EMAIL"], os.environ.get("YOUTUBE_CHANNEL_ID", ""),
                    on("PUBLISH_ENABLED"), on("API_PROJECT_AUDITED"))


if __name__ == "__main__":
    for r in run_next(GcsStore(os.environ["STATE_BUCKET"]), GcsStore(os.environ["BUNDLE_BUCKET"]), LazyYouTube(), settings()):
        print(json.dumps(r))
