# 0002: In-memory queue between order events and notification sending
Status: Accepted
Date: 2026-12-13

## Context
Notifications were sent directly while the order event was being handled. A slow or
failing email/SMS channel would block the order flow, and a failed message was lost.

## Decision
Order events put a Notification on an EventQueue. A NotificationWorker thread takes
items from the queue, sends them, and retries up to 3 times. The rest of the code
depends on the EventQueue interface, using Python's queue.Queue behind it.

## Alternatives Considered
- **Direct call (before)**: simplest, but couples order handling to the providers.
- **RabbitMQ or Kafka**: durable and can run across machines, but needs an extra
  server to install and operate.

## Consequences
Positive:
- Changing an order status returns without waiting for the message to be sent.
- A temporary channel failure is retried.
- A real broker can be added as another EventQueue implementation.

Negative (the trade-off we accept):
- Queued messages are lost if the program stops.
- Delivery results are kept in memory only.
- One worker, so messages are sent one at a time.
- Retries wait 0.5 s and then 1 s between attempts, but the delays are fixed and there is no timeout or circuit breaker.
