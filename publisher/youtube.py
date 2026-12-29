"""The few YouTube Data API calls the publishing job needs."""
import time

import requests

API = "https://www.googleapis.com/youtube/v3"
UP = "https://www.googleapis.com/upload/youtube/v3"
SCOPES = ["https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube.readonly"]


class YouTube:
    def __init__(self, creds: dict):
        r = requests.post("https://oauth2.googleapis.com/token", timeout=30, data={
            "client_id": creds["client_id"], "client_secret": creds["client_secret"],
            "refresh_token": creds["refresh_token"], "grant_type": "refresh_token"})
        if r.status_code != 200:  # never print the response: it can hold secrets
            raise RuntimeError(f"YouTube sign-in failed ({r.status_code}); run infra/youtube_signin.py again")
        self.h = {"Authorization": "Bearer " + r.json()["access_token"]}

    def _get(self, path, **params):
        r = requests.get(f"{API}/{path}", params=params, headers=self.h, timeout=30)
        r.raise_for_status()
        return r.json()

    def _channel(self):
        items = self._get("channels", part="id,contentDetails", mine="true").get("items", [])
        if len(items) != 1:
            raise RuntimeError("expected exactly one channel")
        return items[0]

    def channel_id(self):
        return self._channel()["id"]

    def find_by_tag(self, tag):
        """Look through every upload on the channel for this lesson's tag."""
        uploads = self._channel()["contentDetails"]["relatedPlaylists"]["uploads"]
        page = ""
        while True:
            try:
                j = self._get("playlistItems", part="contentDetails", playlistId=uploads, maxResults=50, pageToken=page)
            except requests.HTTPError as e:
                if e.response.status_code == 404:  # a new channel has no uploads list yet
                    return None
                raise
            ids = [i["contentDetails"]["videoId"] for i in j.get("items", [])]
            if ids:
                for v in self._get("videos", part="snippet", id=",".join(ids)).get("items", []):
                    if tag in v["snippet"].get("tags", []):
                        return v["id"]
            page = j.get("nextPageToken")
            if not page:
                return None

    def start_upload(self, m, size):
        body = {"snippet": {k: m[k] for k in ("title", "description", "tags", "categoryId", "defaultLanguage")},
                "status": {k: m[k] for k in ("privacyStatus", "selfDeclaredMadeForKids", "containsSyntheticMedia")}}
        r = requests.post(f"{UP}/videos", params={"uploadType": "resumable", "part": "snippet,status",
                                                  "notifySubscribers": "true"},
                          headers={**self.h, "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)},
                          json=body, timeout=60)
        r.raise_for_status()
        return r.headers["Location"]

    def send(self, session, data):
        """Continue the upload. Returns the video ID, or None if the upload link has expired."""
        size = len(data)
        for n in range(6):
            time.sleep(min(30, 2 ** n - 1))
            r = requests.put(session, headers={**self.h, "Content-Range": f"bytes */{size}"}, timeout=60)
            if r.status_code in (200, 201):
                return r.json()["id"]
            if r.status_code in (404, 410):
                return None
            if r.status_code != 308:
                r.raise_for_status()
            at = int(r.headers["Range"].split("-")[1]) + 1 if "Range" in r.headers else 0
            try:
                r = requests.put(session, data=data[at:], timeout=900,
                                 headers={**self.h, "Content-Range": f"bytes {at}-{size - 1}/{size}"})
                if r.status_code in (200, 201):
                    return r.json()["id"]
            except requests.RequestException:
                pass  # ask YouTube how much arrived, then continue from there
        raise RuntimeError("upload did not finish; a later run will continue it")

    def set_thumbnail(self, video, jpg):
        requests.post(f"{UP}/thumbnails/set", params={"videoId": video, "uploadType": "media"}, data=jpg,
                      headers={**self.h, "Content-Type": "image/jpeg"}, timeout=60).raise_for_status()

    def status(self, video):
        items = self._get("videos", part="status", id=video).get("items", [])
        return items[0]["status"] if items else {}
