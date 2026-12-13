import time
from threading import Thread

from e_commerce_notification_system.service.templates import build_message


class NotificationWorker:
    """Consumer: takes notifications off the queue and sends them."""

    def __init__(self, queue, notification_service, max_attempts=3,
                 retry_delays=(0.5, 1.0), sleep=time.sleep):
        self.queue = queue
        self.service = notification_service
        self.max_attempts = max_attempts
        self.deliveries = []  # (notification, "SENT" or "FAILED", attempts)
        self.retry_delays = retry_delays
        self.sleep = sleep

    def start(self):
        Thread(target=self._run, daemon=True).start()

    def _run(self):
        while True:
            notification = self.queue.consume()
            try:
                self._deliver(notification)
            finally:
                self.queue.task_done()

    def _deliver(self, n):
        for attempt in range(1, self.max_attempts + 1):
            try:
                message = build_message(n.status, n.order_id)
                self.service.send(n.channel, n.recipient, message)
            except Exception as error:  # a failed send must not stop the worker
                print(f"Attempt {attempt} failed for order {n.order_id}: {error}")
                if attempt < self.max_attempts:
                    self.sleep(self.retry_delays[min(attempt - 1, len(self.retry_delays) - 1)])
            else:
                self.deliveries.append((n, "SENT", attempt))
                return
        self.deliveries.append((n, "FAILED", self.max_attempts))
