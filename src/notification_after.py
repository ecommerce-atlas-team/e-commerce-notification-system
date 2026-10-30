from abc import ABC, abstractmethod


class Channel(ABC):
    @abstractmethod
    def send(self, recipient, message): ...


class EmailChannel(Channel):
    def send(self, recipient, message):
        print(f"[EMAIL to {recipient}] {message}")


class SmsChannel(Channel):
    def send(self, recipient, message):
        print(f"[SMS to {recipient}] {message}")


class FileLogger:
    def log(self, text):
        with open("delivery_log.txt", "a") as f:
            f.write(text + "\n")


class NotificationService:
    def __init__(self, channels, logger):
        self.channels = channels
        self.logger = logger

    def send(self, channel, recipient, message):
        self.channels[channel].send(recipient, message)
        self.logger.log(f"{channel} | {recipient} | {message}")


if __name__=="__main__":
    service = NotificationService(
        channels={"email": EmailChannel(), "sms": SmsChannel()},
        logger=FileLogger(),
    )
    service.send("email", "a@example.com", "Your order 101 is confirmed.")
    service.send("sms", "0912345678", "Payment for order 101 was received.")