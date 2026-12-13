# Design Patterns Applied

## Factory (Creational, M3)
- Where: `src/e_commerce_notification_system/factory.py`
- Why: Channel creation is in one place. Adding a new channel (e.g. Push) only means adding one line to the registry.

## Decorator (Structural, M3)
- Where: `src/e_commerce_notification_system/decorators.py`
- Why: `LoggingChannel` adds logging to any channel without changing the channel class.

## Observer (Behavioral, M4)
- Where: `src/e_commerce_notification_system/observer.py`
- Why: When an order status changes, `OrderService` publishes it and every subscriber (one `QueueSubscriber` per channel) reacts, without the caller knowing who they are. Subscribers put a notification on the queue (ADR 0002).

## Output Evidence
```text
[EMAIL to customer@example.com] Your order 002f19a65a2ddd70a090297872e6d64e has been shipped.
[EMAIL to customer@example.com] Your order 00010242fe8c5a6d1ba2dd792cb16214 has been delivered.
[EMAIL to customer@example.com] Your order 00310b0c75bb13015ec4d82d341865a4 was canceled.
```

## Data Flow
API or run_demo.py -> OrderService -> OrderRepository -> OrderEvents (Observer) -> QueueSubscriber -> EventQueue -> NotificationWorker -> NotificationService -> LoggingChannel (Decorator) -> Email/SMS channel (created by ChannelFactory)
