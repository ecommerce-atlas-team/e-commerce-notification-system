from e_commerce_notification_system.notification_after import Channel


class LoggingChannel(Channel):
    def __init__(self, channel, log_file="delivery_log.txt"):
        self._channel = channel
        self._log_file = log_file

    def send(self, recipient, message):
        with open(self._log_file, "a", encoding="utf-8") as f:
            f.write(f"SENDING | {recipient} | {message}\n")
        self._channel.send(recipient, message)