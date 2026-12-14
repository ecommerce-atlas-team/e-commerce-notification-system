# e-commerce-notification-system
Python e-commerce system with event-driven notifications, built for our Software Design & Architecture course.
## System
When an order status changes, the customer receives an Email/SMS notification (simulated). The project uses MVC with a layered backend.

## Features
- Order status changes (confirmed, shipped, delivered, canceled)
- Email/SMS notifications (simulated)
- Notification queue with retry
- Web page to send notifications and see delivery results

## Technology
Python, FastAPI, Jinja2, pandas, uv

## Team
- YOON MADI KHIN
- MAY THIN KHAING
- KHIN PHONE TWIN

## How to Run
```bash
uv sync
uv run python scripts/run_demo.py                  # queue demo
uv run python -m unittest discover tests  tests
uv run uvicorn e_commerce_notification_system.controller.api:api
```
Then open http://127.0.0.1:8000 for the web page, or http://127.0.0.1:8000/docs for the API.

## Sprint A Checklist
- [x] Repository scaffolded with a clear package structure (M1)
- [x] At least one deliberate SOLID refactor, documented (before/after) (M2)
- [x] At least two creational or structural patterns applied where they genuinely fit (M3)
- [x] At least one behavioral pattern applied where it genuinely fits (M4)
- [x] An explicit architectural style chosen and justified in writing (M5)

## Development Note
In Sprint A, all three members worked together on a single laptop (mob programming)
and commits were made from one account.