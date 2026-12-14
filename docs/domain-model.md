# Domain model and service decomposition
## Domain objects
- **Order**: data read from the Olist CSV files: order ID, customer ID, city, state, status, purchase and delivery dates, total price, payment type and review score.
- **Notification**: one message waiting to be sent: order ID, status, channel and recipient. It is immutable (a frozen dataclass).
## Bounded contexts
### Ordering
Knows about orders and their status. It includes `Order`, `OrderRepository` and `OrderService`.
### Notification
Knows about messages, channels, delivery and retries. It includes `Notification`, the templates, the event queue, `NotificationWorker` and the channels.
## Boundary between the contexts
The boundary is the order status event. The Ordering context publishes "this order now has this status" through `OrderEvents`. `QueueSubscriber` translates it into a `Notification`. After that point the Notification context does not need the full order, its price or its reviews.
The boundary is logical. The two contexts are not separate deployable packages.
## Service decomposition (one service)
The system is a single Python application: the API, the business logic, the in-memory queue and the worker thread run in one process.
We did not split it because:
- the system is small and one team of three builds it;
- no part needs to scale on its own;
- separate Ordering and Notification services would need network calls, a message broker, separate deployment and handling of partial failures, which is a lot of work for little benefit here.
We prepared for a later split: the two contexts communicate only through events and the `EventQueue` interface. A broker such as RabbitMQ could be added as another implementation, and the worker could then move to its own service.