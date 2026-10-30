# SOLID Refactor: Notification Service

## 1. Problem (Before)
- File: notification_before.py
- The NotificationService class sends Email and SMS in one place using if/else
- Violated principles:
  - SRP – one class handles sending, logging, and channel selection
  - OCP – adding a new channel (e.g. Push) requires modifying existing code

## 2. Refactor (After)
- File: notification_after.py
- Extracted a Notifier abstraction (interface) with separate EmailNotifier and SmsNotifier classes
- NotificationService depends only on the abstraction (DIP)
- Adding a new channel only requires adding a new class (OCP)

## 3. Principles Applied
| Principle | Before | After |
|—|—|—|
| SRP | One class sends, logs, and selects the channel | Each notifier class has a single responsibility |
| OCP | New channel means editing the if/else block | New channel means adding a new class, no edits needed |
| DIP | Service depends on concrete sending logic | Service depends on the Notifier abstraction |

## 4. Output Evidence
Your order 101 is confirmed.
Payment for order 101 was received.