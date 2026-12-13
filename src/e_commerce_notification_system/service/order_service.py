from e_commerce_notification_system.model.notification import Notification
from e_commerce_notification_system.service.templates import TEMPLATES


class OrderService:
    def __init__(self, repository, events):
        self.repository = repository
        self.events = events

    def list_orders(self, limit=10):
        return self.repository.get_all()[:limit]

    def change_status(self, order_id, status):
        if status not in TEMPLATES:
            raise ValueError(f"Unknown status: {status}")
        order = self.repository.get_by_id(order_id)
        if order is None:
            raise LookupError(f"Order not found: {order_id}")
        self.events.publish(order, status)


class QueueSubscriber:
    """Observer subscriber that puts a notification on the queue."""

    def __init__(self, queue, channel):
        self.queue = queue
        self.channel = channel

    def __call__(self, order, status):
        self.queue.publish(
            Notification(order.order_id, status, self.channel, self._recipient(order))
        )

    def _recipient(self, order):
        # Olist is anonymised (no emails or phone numbers), so contacts are made up.
        if self.channel == "email":
            return f"{order.customer_id[:8]}@example.com"
        return f"sms-{order.customer_id[:8]}"
