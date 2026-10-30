# 0001: Architecture Style
Status: Accepted
Date: 2026-10-30

## Context
Our group is developing an E-commerce Notification System that delivers order and promotion messages to customers through email and SMS as part of the Software Design and Architecture course project.
The system must support notification sending, message templates, and delivery tracking across email and SMS. It is being built by a team of three students working in parallel, so the codebase needs a clear structure in which each member can own a separate part of the system without causing merge conflicts.
The project must also remain easy to extend and test as new features, such as additional notification channels, are added in later sprints. We therefore need to choose an architectural style early, before most of the code is written.

## Decision
We will use a Layered Architecture with these layers: Controller -> Service -> Repository -> Data source (Olist csv files). The Model package holds the shared domain objects used by all layers. Each layer only calls the layer directly below it.

## Alternatives Considered
- **Event-driven architecture**: fits notification delivery well, but is more complex to build and debug. Too heavy for a three-person student project at this stage.
- **Microservices**: allows independent scaling, but adds deployment and networking overhead that the team does not need yet.
- **Plain MVC without service/repository layers**: simpler, but business logic would end up in controllers, making it harder to test.

## Reasons
- Team members can work on different layers in parallel.
- Each layer can be tested on its own.
- It fits our stack (Python, with pandas reading the Olist CSV data).
- It is simple and easy for the whole team to understand.

## Consequences
Positive:
Clear separation of concerns makes the code easier to read, maintain, and document.
Changes to one layer, such as switching the database, have limited impact on the others.
New team members can quickly see where each piece of code belongs.
Inside the Service layer we use the Observer pattern (OrderEvents) for order status events. This is in-process only, not a full event-driven architecture.

Negative:
Every request passes through all layers, which adds some overhead and extra code for simple operations.
A feature that spans several layers, such as adding a new notification type, requires edits in many places.
If the layers are not kept strict, business logic can leak into the Controller layer, so the team must review code to keep the boundaries clean.
Layered architecture may not scale well if the system later needs to handle very high volumes of notifications, where an event-driven design could fit better.