from e_commerce_notification_system.model.notification import Notification
from e_commerce_notification_system.service.templates import TEMPLATES


class OrderService:
    def __init__(self, repository, events):
        self.repository = repository
        self.events = events

    def list_orders(self, page=1, per_page=20, status="", search=""):
        """Return (orders on this page, total matching orders)."""
        orders = self.repository.get_all()
        if status:
            orders = [o for o in orders if o.order_status == status]
        if search:
            orders = [o for o in orders if search.lower() in o.order_id]
        total = len(orders)
        start = (max(page, 1) - 1) * per_page
        return orders[start:start + per_page], total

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
