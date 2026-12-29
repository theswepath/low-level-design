"""Composition: a service HAS channels. It never needs to know which ones."""
from typing import Protocol


class Channel(Protocol):
    def send(self, user: str, message: str) -> str: ...


class EmailChannel:
    def send(self, user: str, message: str) -> str:
        return f"[EMAIL] {user}: {message}"


class SmsChannel:
    def send(self, user: str, message: str) -> str:
        return f"[SMS] {user}: {message}"


class PushChannel:
    def send(self, user: str, message: str) -> str:
        return f"[PUSH] {user}: {message}"


class SlackChannel:
    def send(self, user: str, message: str) -> str:
        return f"[SLACK] {user}: {message}"


class NotificationService:
    def __init__(self, channels: list[Channel]) -> None:
        self._channels = list(channels)

    def add_channel(self, channel: Channel) -> None:
        self._channels.append(channel)

    def notify_user(self, user: str, message: str) -> list[str]:
        return [channel.send(user, message) for channel in self._channels]
