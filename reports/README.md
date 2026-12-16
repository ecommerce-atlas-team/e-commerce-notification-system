# Project report: Software Design and Architecture

Copy this file (and this whole `reports/` folder) into your own project repository at
`<your-repo>/reports/README.md`, and fill it out as your project progresses. Replace each
`--- answer here ---` placeholder with your actual answer: don't rename headings or remove
questions, since this file may be scraped/validated automatically.

For any question asking for a screenshot or diagram, save the image under `reports/figures/` and
reference it as:

```markdown
![description](figures/<image>.png)
```

## Overall project checklist

This checklist is *exhaustive*: nobody is expected to check every box. See the module-tagged
checklist on the [Projects page](../pages/projects.md) for the full list; this is a condensed
version for quick reference while filling out the report.

* [x] Repository scaffolded, SOLID refactor documented, patterns applied (M1-M4, Sprint A)
* [x] Architectural style chosen and justified (M5)
* [x] Domain model and service decomposition documented (M6, M7)
* [x] Resilience patterns applied to at least one call (M8)
* [x] Architecture Decision Records written (M9)
* [x] Quality attribute evaluated and a refactor made in response (M10)
* [x] Report filled out and submitted (Sprint B)

## Group information

### Question 1: Group members

> List the group number and the student/member ID for each team member.

- May Thin Khaing: 250504510
- Yoon Madi Khin: 240504524
- Khin Phone Twin: 250504531

### Question 2: Third-party frameworks

> Did you use any open-source frameworks or libraries not covered in the course? Which ones, and
> how did they help?

We used FastAPI to build the API, with Pydantic to validate request data, and Uvicorn to run the server. We used pandas to load, clean and group the Olist e-commerce CSV data from Kaggle. We used uv to manage dependencies and run the project. These tools let us focus on the architecture and design patterns instead of low-level web and data handling code.

## Structure and design principles (Modules 1-2)

### Question 3: Package structure

> How is your codebase organized into packages/modules? What was the reasoning behind that
> structure?


Our code is in `src/e_commerce_notification_system/` and is organized by responsibility:

- `controller/` receives HTTP requests and calls the services.
- `view/` holds the HTML template for the web page.
- `service/` holds the business logic: changing order status, building messages and the notification worker.
- `repository/` reads order data from the Olist CSV files.
- `model/` contains the domain objects, `Order` and `Notification`.
- `messaging/` contains the event queue interface and its in-memory implementation.

The files `factory.py`, `decorators.py` and `observer.py` hold our design patterns, and `notification_after.py` holds the channel classes and the notification service. `app.py` creates the objects and connects them.

We chose this structure to separate concerns. Each layer can be tested and changed with less effect on the others, and three team members can work on different parts in parallel.

### Question 4: SOLID in practice

> Describe one place where you deliberately applied a SOLID principle (or refactored toward one).
> Include a short before/after comparison.


We refactored our notification service toward the Single Responsibility, Open/Closed and Dependency Inversion principles.

Before (`notification_before.py`), one class built the message, chose the channel with if/else, sent it and wrote the log:

```python
if channel == "email":
    print(f"[EMAIL to {recipient}] {message}")
elif channel == "sms":
    print(f"[SMS to {recipient}] {message}")
```

Adding a new channel meant editing this class.

After (`notification_after.py`), we created a `Channel` abstraction with `EmailChannel` and `SmsChannel` implementations. `NotificationService` receives its channels and logger from outside:

```python
self.channels[channel].send(recipient, message)
self.logger.log(f"{channel} | {recipient} | {message}")
```

Logging moved to `FileLogger`, and message text moved to `service/templates.py`. A new channel now needs a new class and one line in `ChannelFactory`, while `NotificationService` stays unchanged.

## Design patterns (Modules 3-4)

### Question 5: Creational or structural patterns

> Which creational or structural patterns did you use, and what problem did each one solve in
> your system? If you considered one and decided against it, say why.


We used two patterns.

**Factory (creational), `factory.py`.** The application needs to create email and SMS channels by name. `ChannelFactory` keeps a registry that maps `"email"` and `"sms"` to their classes, so creation is in one place and the rest of the code does not depend on how a channel is built. An unknown name raises a clear `ValueError`. Adding a push channel would need a new class and one registry entry.

**Decorator (structural), `decorators.py`.** We wanted to record every send attempt without changing each channel class. `LoggingChannel` implements the same `Channel` interface, wraps another channel, writes a "SENDING" line to `delivery_log.txt` and then calls the wrapped channel. Because the interface is the same, `NotificationService` cannot tell the difference, and the logging works for every channel.

The alternative to the decorator was to put logging code inside `EmailChannel` and `SmsChannel`. We did not do that because it repeats code and gives each channel two responsibilities.

### Question 6: Behavioral patterns

> Which behavioral patterns did you use, and what problem did each one solve?

We used the Observer pattern in `observer.py`.

When an order changes status, several things may need to react. `OrderService` should not need to know which notification channels exist. `OrderEvents` is the subject: it keeps a list of subscribers and calls each one when `publish(order, status)` is called.

In `app.py` we subscribe one `QueueSubscriber` (defined in service/order_service.py) per channel, one for email and one for SMS. Each subscriber creates a `Notification` and puts it on the event queue. `OrderService` only publishes the event.

This solves a coupling problem. To add a new reaction, such as a push notification or an audit record, we subscribe another object and do not edit `OrderService`. The cost is that the flow is less direct: to see what happens after a status change, a reader has to look at the subscriptions in `app.py`. The pattern works inside one process only, so it is not a full event-driven architecture.

## Architectural style (Module 5)

### Question 7: Architectural style

> Which architectural style did you choose (layered, event-driven, microservices, or another)?
> What quality attributes drove that choice, and what did you give up to get them?


We use **MVC** with a **layered architecture**. The View is an HTML template, the Controllers are `api.py` and `web.py`, and the Model is the domain objects, services and repository. The layers are Controller -> Service -> Repository -> data source (Olist CSV files), with the Model package shared between layers. The main quality attributes behind this choice were maintainability, testability and simplicity.

The controller only handles HTTP, the service holds business rules, and the repository hides how data is read. This lets us change the data source or test a service without changing the other layers. It also let three students work on different parts in parallel.

We considered an event-driven architecture and microservices. Both would help with scaling and loose coupling, but they need extra infrastructure and make debugging harder for a small team. We gave up independent scaling and independent deployment: the whole system runs and fails as one process. Simple requests also pass through several layers, which adds some code, and a feature that crosses layers needs edits in several files.

Inside this structure we still use an Observer and an in-memory queue, so that sending notifications is separated from changing the order status.

## Domain-driven design (Module 6)

### Question 8: Domain model

> Describe your domain model. Did you identify more than one bounded context? If yes, what is the
> boundary between them?


Our main domain objects are `Order` and `Notification`.

`Order` holds the data read from Olist: order ID, customer ID, city, state, status, purchase and delivery dates, total price, payment type and review score. `Notification` is one message waiting to be sent: order ID, status, channel and recipient. It is immutable (a frozen dataclass).

We identified two bounded contexts:

- **Ordering**: knows about orders and their status. It includes `Order`, `OrderRepository` and `OrderService`.
- **Notification**: knows about messages, channels, delivery and retries. It includes `Notification`, the templates, the queue, the worker and the channels.

The boundary between them is the order status event. Ordering publishes "this order now has this status" through `OrderEvents`, and `QueueSubscriber` translates it into a `Notification`. After that point, the Notification context does not need the full order, its price or its reviews.

The boundary is logical. The two contexts are not separate deployable packages.

## Microservices (Module 7)

### Question 9: Service decomposition

> Is your system one service or several? If several, how did you decide the boundaries? If one,
> explain why splitting it further would not have helped.


Our system is **one service**. It runs as a single Python application that contains the API, the business logic, the in-memory queue and the worker thread.

We did not split it because the system is small, one team of three builds it, and there is no real load that needs one part to scale alone. Separate Order and Notification services would require network communication, a message broker, separate deployment and handling of partial failures. This would add much work and little benefit for this project.

We still prepared for a later split. The two bounded contexts communicate through events and a queue, and the rest of the code depends on the `EventQueue` interface. A broker such as RabbitMQ could be added as another implementation, and the worker could then move to its own service.

### Question 10: API design

> How do your services (or your service and its clients) communicate? Describe the API contract
> for at least one endpoint.


Clients communicate with our service through a REST API built with FastAPI. Inside the service, parts communicate through method calls, the Observer and the queue.

**Change an order status**

`POST /orders/{order_id}/status`

```json
{"status": "shipped"}
```

Allowed values are `confirmed`, `shipped`, `delivered` and `canceled`.

- `202 Accepted` with `{"queued": true}`: the notifications were queued.
- `400 Bad Request`: unknown status.
- `404 Not Found`: the order does not exist.

We return 202 because the messages are sent later by the worker. The endpoint sends notifications for the new status; it does not save the status back to the CSV data.

**Web page (MVC)**

`GET /` shows orders and delivery results. The form sends `POST /ui/status` with `order_id` and `status`, then redirects to `/`.

**Read delivery results**

`GET /deliveries` returns a list with `order_id`, `channel`, `result` (`SENT` or `FAILED`) and `attempts`.

## Distributed systems and resilience (Module 8)

### Question 11: Resilience patterns

> Where did you apply a retry, timeout, or circuit breaker? What failure was it protecting
> against?


We applied a retry pattern with a short delay in service/notification_worker.py. It protects the call to the email or SMS channel, which represents an external provider.

If sending raises an error, the worker waits and tries again, up to three attempts in total. It waits 0.5 seconds after the first failure and 1 second after the second, and does not wait after the last attempt. If an attempt succeeds, the result is recorded as SENT with the number of attempts. If all three fail, it is recorded as FAILED and the worker continues with the next notification, so one failure does not stop the others.

Our unit tests use a fake service that fails on purpose. They check success, success after two failures, failure after three attempts, and the delays between attempts (the sleep function is injected, so the tests do not wait).

The limitation is that the delays are fixed and we have no timeout or circuit breaker. A provider outage longer than the three attempts would still cause the message to fail. The providers are simulated in this project.

### Question 12: Consistency trade-offs

> Did any part of your system have to choose between consistency and availability? How did you
> resolve it?


Yes. When an order status changes, we could wait until the message is sent, or accept the request first and send later. We chose availability and fast response: the API puts the notification on a queue and returns `202`. The delivery result is therefore not known immediately and is checked later through `GET /deliveries`. Queued messages and results are kept in memory and are lost if the program stops.

## Architecture documentation (Module 9)

### Question 13: Architecture Decision Records

> Include at least one Architecture Decision Record (context, decision, consequences) for a real
> trade-off your group made.

**ADR 0002: In-memory queue between order events and notification sending** (`docs/adr/0002-notification-queue.md`)

**Context.** Notifications were sent directly while the order event was handled. A slow or failing channel would block the order flow, and a failed message was lost.

**Decision.** Order events put a `Notification` on an `EventQueue`. A `NotificationWorker` thread takes items from the queue, sends them and tries up to three times. We use Python's `queue.Queue` behind our own interface.

**Alternatives.** A direct call is simplest but couples order handling to the providers. RabbitMQ or Kafka are durable but need an extra server.

**Consequences.** A status change returns without waiting for delivery, temporary failures are retried, and a real broker can be added later. The trade-off is that queued messages are lost if the program stops, results are kept only in memory, and one worker sends messages one at a time. Retries use a short fixed delay (0.5 s, then 1 s).

We also recorded the architecture style in ADR 0001.

### Question 14: Architecture diagram

> Include a C4-style (or equivalent) diagram of your overall system architecture and explain the
> steps in it.


![C4 diagram of the e-commerce notification system](figures/c4.png)

**Context.** Shop staff or a shop system changes an order status. The E-commerce Notification System then informs the customer by email or SMS. Both providers are simulated.

**Containers.** An API client calls one Python application over HTTP. The application runs FastAPI, an in-memory queue and a worker thread. It reads order data from the Olist CSV files and appends to `delivery_log.txt`.

**Components and steps.**

1. The API controller receives a status change and calls `OrderService`.
2. `OrderService` checks that the status is known and asks `OrderRepository` for the order.
3. If the order exists, the service publishes an event through `OrderEvents`.
4. There is one `QueueSubscriber` for each channel. Each creates a `Notification` and puts it on the `EventQueue`.
5. The API returns `202` without waiting for delivery.
6. `NotificationWorker` takes a notification from the queue and builds the message from a template.
7. `NotificationService` chooses the channel. `LoggingChannel` records the attempt and passes it to the email or SMS channel, which were created by `ChannelFactory`.
8. If sending fails, the worker tries again, up to three attempts, and records `SENT` or `FAILED`.

For the web page, `web.py` takes the place of the API controller: it calls `OrderService` and renders the `index.html` View.

The diagram source is in `docs/diagrams/c4.md`.

## Quality evaluation and refactoring (Module 10)

### Question 15: Quality attribute scenario

> State one quality attribute scenario you evaluated your design against (for example: "the
> system should handle a 10x traffic spike without manual intervention"). What did the evaluation
> find?

**Scenario**

- **Stimulus:** the email or SMS channel fails while a notification is being sent.
- **Environment:** normal operation, with a temporary provider failure.
- **Response:** the order status request still succeeds, and the system retries the message.
- **Response measure:** the API accepts the request without waiting for delivery, and a message that fails at most two times is delivered on the next attempt. After three failures it is recorded as `FAILED`.

**Evaluation.** In the earlier design the notification was sent directly while the order event was handled. A slow channel blocked the order flow and a failed message was lost, so the design did not satisfy the scenario.

After adding the queue, the worker and a short delay between retries, our unit tests confirm delivery after two failures, a FAILED record after three failures, and waits of 0.5 s and 1 s between attempts. The evaluation also showed remaining weaknesses: the delays are short and fixed, so an outage longer than the three attempts is not survived, and queued messages are lost if the program stops.

### Question 16: Refactor driven by the evaluation

> Describe a refactor you made as a direct result of that evaluation.


We made two changes as a result of the evaluation. First, we replaced the direct send with a queue and a worker (ADR 0002). QueueSubscriber now only puts a Notification on the EventQueue, and NotificationWorker consumes it in a separate thread, sends it and retries up to three times. Order handling is no longer blocked by the channel, and one failed message does not stop the worker.

Second, we added a delay between retries (0.5 s, then 1 s), so a provider that is down for a moment gets time to recover. The sleep function is passed into the worker, which lets the tests check the delays without waiting. We added five unit tests with a fake failing service to check this behaviour.

## Overall discussion

### Question 17: Struggles

> What were the biggest struggles in the project, and how did you address them?


**Data.** The Olist dataset is split into several CSV files, so we had to clean and merge them. One order can have several item rows, so the repository groups the rows into one `Order`. The merged file is too large for Git, so we build it locally with `scripts/merge.py` and fall back to the committed cleaned orders file.

**Missing contact details.** Olist is anonymised and has no email addresses or phone numbers. We generate placeholder recipients from the customer ID and simulate sending.

**Blocking and failures.** Sending directly from the order event meant a failing channel could affect order handling. We addressed this with a queue, a worker thread and retries, and kept the queue behind an interface.

**Scope.** Our early description listed features such as payment processing that are outside this project. We focused on order status notifications so that we could apply the patterns properly.

**Teamwork.** In Sprint A we worked together on one laptop, so commits came from one account. In Sprint B members committed from their own accounts, and we had to pull before pushing to combine our work.

### Question 18: Contributions and AI tool usage

> State each team member's individual contributions. Additionally, state if/how you used
> generative AI tools (ChatGPT, Copilot, etc.) in the project.


**Contributions**

In Sprint A, all three members worked together on one laptop (mob programming), and commits were made from one account. In Sprint B:

- **Yoon Madi Khin:** API controller and application setup and webpage design.
- **May Thin Khaing:** notification queue, report and domain model.
- **Khin Phone Twin:** repository updates, tests and C4 diagrams, retry delay, domain model.

**AI tool usage**

We used generative AI tools, including Claude and another AI assistant. They helped us plan the project steps, suggest code, troubleshoot terminal commands, and draft documentation and report answers. We ran the unit tests to check that the code works.

### Question 19: Extras

> Did you implement anything not covered by the questions above? What, and why?


We cleaned and merged the real Olist e-commerce dataset with our own scripts, so the system works with real order IDs and statuses. We also added unit tests for the retry behaviour and a `scripts/run_demo.py` script that queues notifications for shipped, delivered and canceled orders.
