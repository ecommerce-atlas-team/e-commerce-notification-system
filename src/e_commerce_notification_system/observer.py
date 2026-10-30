class OrderEvents:
    def __init__(self):
        self._subscribers = []

    def subscribe(self, service, channel, recipient):
        self._subscribers.append((service, channel, recipient))

    def order_confirmed(self, order_id):
        for service, channel, recipient in self._subscribers:
            service.send(
                channel, recipient, f"Your order {order_id} is confirmed."
            )

    def order_shipped(self, order_id):
        for service, channel, recipient in self._subscribers:
            service.send(channel, recipient, f"Your order {order_id} has been shipped.")
    def order_delivered(self, order_id):
        for service, channel, recipient in self._subscribers:
            service.send(channel, recipient, f"Your order {order_id} has been delivered.")
    def order_canceled(self, order_id):
        for service, channel, recipient in self._subscribers:
            service.send(channel, recipient, f"Your order {order_id} was canceled.")
    