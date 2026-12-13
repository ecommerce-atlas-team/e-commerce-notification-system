from abc import ABC, abstractmethod
from queue import Queue


class EventQueue(ABC):
    """What the rest of the system knows about a queue (ADR 0002)."""

    @abstractmethod
    def publish(self, item): ...

    @abstractmethod
    def consume(self): ...

    @abstractmethod
    def task_done(self): ...

    @abstractmethod
    def join(self):
        """Block until every published item has been processed."""


class InMemoryEventQueue(EventQueue):
    def __init__(self):
        self._queue = Queue()

    def publish(self, item):
        self._queue.put(item)

    def consume(self):
        return self._queue.get()

    def task_done(self):
        self._queue.task_done()

    def join(self):
        self._queue.join()
