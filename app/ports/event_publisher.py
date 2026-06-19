from typing import Protocol


class EventPublisher(Protocol):
    def publish(self, topic: str, payload: bytes) -> None: ...
