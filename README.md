# e-commerce-notification-system
Python e-commerce system with event-driven notifications, built for our Software Design & Architecture course.
## System
Customers browse products, place orders, make payments, and receive a notification (Email/SMS) whenever the order status changes. This is an online store system.

## Features
- Customer management
- Product catalog
- Order placement
- Payment processing
- Event-driven notification (Email/SMS)

## Technology
Python, FastAPI, SQLAlchemy, pandas, uv

## Team
- YOON MADI KHIN
- MAY THIN KHAING
- KHIN PHONE TWIN

## How to Run
```bash
uv sync
uv run python run_demo.py                  # queue demo
uv run python -m unittest discover tests   # tests
uv run uvicorn e_commerce_notification_system.controller.api:api
```
Then open http://127.0.0.1:8000/docs to try the API.

## Sprint A Checklist
- [x] Repository scaffolded with a clear package structure (M1)
- [x] At least one deliberate SOLID refactor, documented (before/after) (M2)
- [x] At least two creational or structural patterns applied where they genuinely fit (M3)
- [x] At least one behavioral pattern applied where it genuinely fits (M4)
- [x] An explicit architectural style chosen and justified in writing (M5)

## Development Note
All three members worked together on a single laptop (mob programming).
Commits were made from one account.