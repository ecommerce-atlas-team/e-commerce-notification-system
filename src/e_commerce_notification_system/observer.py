class OrderEvents:
    """Observer subject: tells every subscriber that an order changed status."""

    def __init__(self):
        self._subscribers = []

    def subscribe(self, subscriber):
        self._subscribers.append(subscriber)

    def publish(self, order, status):
        for subscriber in self._subscribers:
            subscriber(order, status)
