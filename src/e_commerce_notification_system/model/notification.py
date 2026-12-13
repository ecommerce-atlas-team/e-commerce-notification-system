from dataclasses import dataclass


@dataclass(frozen=True)
class Notification:
    """One message waiting in the queue."""

    order_id: str
    status: str
    channel: str
    recipient: str
