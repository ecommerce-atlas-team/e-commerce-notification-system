"""Builds the objects and connects them (used by the demo and the API)."""

from e_commerce_notification_system.decorators import LoggingChannel
from e_commerce_notification_system.factory import ChannelFactory
from e_commerce_notification_system.messaging.event_queue import InMemoryEventQueue
from e_commerce_notification_system.notification_after import (
    FileLogger,
    NotificationService,
)
from e_commerce_notification_system.observer import OrderEvents
from e_commerce_notification_system.repository.order_repository import OrderRepository
from e_commerce_notification_system.service.notification_worker import (
    NotificationWorker,
)
from e_commerce_notification_system.service.order_service import (
    OrderService,
    QueueSubscriber,
)


def build_app(repository=None, channel_names=("email", "sms")):
    queue = InMemoryEventQueue()
    events = OrderEvents()
    for name in channel_names:
        events.subscribe(QueueSubscriber(queue, name))

    notification_service = NotificationService(
        channels={n: LoggingChannel(ChannelFactory.create(n)) for n in channel_names},
        logger=FileLogger(),
    )
    order_service = OrderService(repository or OrderRepository(), events)
    worker = NotificationWorker(queue, notification_service)
    return order_service, worker, queue
