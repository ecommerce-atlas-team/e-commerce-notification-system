from e_commerce_notification_system.observer import OrderEvents
from e_commerce_notification_system.notification_after import (
    NotificationService, FileLogger,
)
from e_commerce_notification_system.factory import ChannelFactory
from e_commerce_notification_system.decorators import LoggingChannel

service = NotificationService(
    channels={
        "email": LoggingChannel(ChannelFactory.create("email")),
        "sms": LoggingChannel(ChannelFactory.create("sms")),
    },
    logger=FileLogger(),
)
service.send("email", "a@example.com", "Your order 101 is confirmed.")
service.send("sms", "0912345678", "Payment for order 101 was received.")
print("__Observer demo__")
events = OrderEvents()
events.subscribe(service, "email", "a@example.com")
events.subscribe(service, "sms", "0912345678")
events.order_confirmed(102)