"""The backup knows how to back up photos. It doesn't know where they end up."""
from typing import Protocol


class PhotoStore(Protocol):
    name: str

    def save(self, photo: str) -> bool:
        """Return False when there is no room left."""
        ...


class MemoryCard:
    name = "Memory card"

    def __init__(self, room: int) -> None:
        self._room_left = room

    def save(self, photo: str) -> bool:
        if self._room_left == 0:
            return False
        self._room_left -= 1
        return True


class CloudFolder:
    """Pretend cloud: always has room. A real one would upload the photo."""
    name = "Cloud folder"

    def save(self, photo: str) -> bool:
        return True


class PhotoBackup:
    def __init__(self, store: PhotoStore) -> None:
        self._store = store

    def run(self, photos: list[str]) -> str:
        saved = sum(self._store.save(photo) for photo in photos)
        return f"{self._store.name}: {saved} saved, {len(photos) - saved} did not fit"
