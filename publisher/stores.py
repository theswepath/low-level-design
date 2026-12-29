"""The same small storage interface for a local folder (dry runs, tests) and Google Cloud Storage."""
import os
from pathlib import Path


class LocalStore:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.root.mkdir(parents=True, exist_ok=True)

    def _p(self, name):
        p = (self.root / name).resolve()
        if self.root not in p.parents:
            raise ValueError("bad name")
        return p

    def get(self, name, start=None, end=None):
        p = self._p(name)
        if not p.is_file():
            return None
        with p.open("rb") as f:
            f.seek(start or 0)
            return f.read() if end is None else f.read(end - (start or 0) + 1)

    def size(self, name):
        p = self._p(name)
        return p.stat().st_size if p.is_file() else None

    def create(self, name, data):
        p = self._p(name)
        p.parent.mkdir(parents=True, exist_ok=True)
        try:
            with os.fdopen(os.open(p, os.O_CREAT | os.O_EXCL | os.O_WRONLY), "wb") as f:
                f.write(data)
            return True
        except FileExistsError:
            return False

    def put(self, name, data):
        p = self._p(name)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)

    def list(self, prefix):
        return sorted(n for f in self.root.rglob("*") if f.is_file()
                      and (n := f.relative_to(self.root).as_posix()).startswith(prefix))


class GcsStore:
    def __init__(self, bucket):
        from google.cloud import storage
        self.b = storage.Client().bucket(bucket)

    def get(self, name, start=None, end=None):
        from google.api_core.exceptions import NotFound
        try:
            return self.b.blob(name).download_as_bytes(start=start, end=end)
        except NotFound:
            return None

    def size(self, name):
        blob = self.b.get_blob(name)
        return blob.size if blob else None

    def create(self, name, data):
        from google.api_core.exceptions import PreconditionFailed
        try:
            self.b.blob(name).upload_from_string(data, if_generation_match=0)
            return True
        except PreconditionFailed:
            return False

    def put(self, name, data):
        self.b.blob(name).upload_from_string(data)

    def list(self, prefix):
        return sorted(x.name for x in self.b.list_blobs(prefix=prefix))
