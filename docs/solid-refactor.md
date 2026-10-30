# SOLID Refactor: Notification Service

## 1. Problem (Before)
- File: notification_before.py
- The NotificationService class sends Email and SMS in one place using if/else
- Violated principles:
  - SRP – one class handles sending, logging, and channel selection
  - OCP – adding a new channel (e.g. Push) requires modifying existing code

## 2. Refactor (After)
- File: `notification_after.py`
- Extracted a `Channel` abstraction (interface) with separate `EmailChannel` and `SmsChannel` classes
- `NotificationService` depends only on the abstraction (DIP)
- Logging is separated into `FileLogger` (SRP)
- Adding a new channel only requires adding a new class (OCP)

## 3. Principles Applied

| Principle | Before | After |
|—|—|—|
| SRP | One class sends, logs, and selects the channel | Each channel class has a single responsibility |
| OCP | New channel means editing the if/else block | New channel means adding a new class, no edits needed |
| DIP | Service depends on concrete sending logic | Service depends on the Channel abstraction |

## 4. Output Evidence
```text
[EMAIL to a@example.com] Your order 101 is confirmed.
[SMS to 0912345678] Payment for order 101 was received.
```