import unittest

from e_commerce_notification_system.messaging.event_queue import InMemoryEventQueue
from e_commerce_notification_system.model.notification import Notification
from e_commerce_notification_system.service.notification_worker import (
    NotificationWorker,
)

class FlakyService:
    """Fails a set number of times, then succeeds."""

    def __init__(self, failures):
        self.failures = failures
        self.sent = []

    def send(self, channel, recipient, message):
        if self.failures > 0:
            self.failures -= 1
            raise ConnectionError("provider down")
        self.sent.append(message)

def run_one(failures, delays=None):
    if delays is None:
        delays = []
    queue = InMemoryEventQueue()
    service = FlakyService(failures)
    worker = NotificationWorker(queue, service, sleep=delays.append)
    queue.publish(Notification("101", "shipped", "email", "a@example.com"))
    worker.start()
    queue.join()
    return worker, service

class NotificationWorkerTest(unittest.TestCase):
    def test_sends_queued_notification(self):
        worker, service = run_one(failures=0)
        self.assertEqual(service.sent, ["Your order 101 has been shipped."])
        self.assertEqual(worker.deliveries[0][1:], ("SENT", 1))

    def test_retries_after_failure(self):
        worker, _ = run_one(failures=2)
        self.assertEqual(worker.deliveries[0][1:], ("SENT", 3))

    def test_marks_failed_after_three_attempts(self):
        worker, service = run_one(failures=5)
        self.assertEqual(service.sent, [])
        self.assertEqual(worker.deliveries[0][1:], ("FAILED", 3))

    def test_waits_between_retries(self):
        delays = []
        run_one(failures=2, delays=delays)
        self.assertEqual(delays, [0.5, 1.0])

    def test_no_wait_after_last_failed_attempt(self):
        delays = []
        run_one(failures=5, delays=delays)
        self.assertEqual(delays, [0.5, 1.0])

if __name__ == "__main__":
    unittest.main()