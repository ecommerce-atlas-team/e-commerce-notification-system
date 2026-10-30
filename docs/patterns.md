# Design Patterns Applied

## Factory (Creational, M3)
- Where: `src/e_commerce_notification_system/factory.py`
- Why: Channel creation is in one place. Adding a new channel (e.g. Push) only means adding one line to the registry.

## Decorator (Structural, M3)
- Where: `src/e_commerce_notification_system/factory.py`
- Why: Channel creation is in one place. Adding a new channel (e.g. Push) only means adding one line to the registry.

## Observer (Behavioral, M4)
- Where: `src/e_commerce_notification_system/observer.py`
- Why: When an order is confirmed, all subscribed channels are notified automatically (event-driven notification).

## Output Evidence
```text
[EMAIL to a@example.com] Your order 102 is confirmed.
[SMS to 0912345678] Your order 102 is confirmed.
```