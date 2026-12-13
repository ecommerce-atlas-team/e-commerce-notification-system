# Design Brief: E-commerce Notification System
## 1. Team
- [YOON MADI KHIN]: [UI and Controller layer]
- [MAY THIN KHAING]: [Model layer and notification logic]
- [KHIN PHONE TWIN]: [Database layer and testing]
## 2. System Domain
E-commerce notification system. It delivers order, payment, and promotion messages to customers through emails and SMS.
## 3. Problem Statement
Online shops need to keep customers informed about their orders and offers. Without a central system, each part of the shop sends messages in its own way, which leads to duplicated code, inconsistent messages, and no record of what was delivered.
## 4. Main Features
- Send notifications through emails and SMS
- Manage message templates (order confirmation, payment received, promotion)
- Track delivery status of each notification
## 5. Out of Scope
- Real payment processing
- Real email or SMS provider integration (simulated in this project)
## 6. Technology
Python, FastAPI, Jinja2, pandas, Git and GitHub.
## 7. Architecture
Layered Architecture (see docs/adr/0001-architecture-style.md).