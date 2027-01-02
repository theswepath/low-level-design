"""A photo service that knows one promise, FileStore, and not where the photos end up."""
from typing import Protocol


class FileStore(Protocol):
    def save(self, name: str, data: str) -> None: ...

    def load(self, name: str) -> str | None: ...


class ServerDisk:
    """Stands in for the disk inside one server. Every server has its own."""

    def __init__(self) -> None:
        self._folder: dict[str, str] = {}

    def save(self, name: str, data: str) -> None:
        self._folder[f"/photos/{name}"] = data

    def load(self, name: str) -> str | None:
        return self._folder.get(f"/photos/{name}")


class CloudBucket:
    """Stands in for cloud storage that every server can reach. A real one adds a network, logins and errors."""

    def __init__(self) -> None:
        self._objects: dict[str, str] = {}

    def save(self, name: str, data: str) -> None:
        self._objects[name] = data

    def load(self, name: str) -> str | None:
        return self._objects.get(name)


class PhotoService:
    """Runs on every server."""

    def __init__(self, store: FileStore) -> None:
        self._store = store

    def upload(self, user: str, photo: str) -> None:
        self._store.save(f"{user}.jpg", photo)

    def show(self, user: str) -> str:
        return self._store.load(f"{user}.jpg") or "not found"
