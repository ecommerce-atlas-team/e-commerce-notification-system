from e_commerce_notification_system.decorators import LoggingChannel
from e_commerce_notification_system.factory import ChannelFactory
from e_commerce_notification_system.notification_after import (
    FileLogger,
    NotificationService,
)
from e_commerce_notification_system.observer import OrderEvents
from e_commerce_notification_system.repository.order_repository import OrderRepository
repo = OrderRepository()

service = NotificationService(
    channels={
        name: LoggingChannel(ChannelFactory.create(name))
        for name in ("email", "sms")
        },
    logger=FileLogger(),
)
events = OrderEvents()
events.subscribe(service, "email", "customer@example.com")
# pick 2 real orders per status and fire the matching event
handlers = {
    "shipped": events.order_shipped,
    "delivered": events.order_delivered,
    "canceled": events.order_canceled,
}
for status, handler in handlers.items():
    for order in repo.get_by_status(status)[:2]:
        handler(order.order_id)