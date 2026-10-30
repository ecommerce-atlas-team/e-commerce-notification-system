from e_commerce_notification_system.notification_after import (
    EmailChannel,
    SmsChannel,
)


class ChannelFactory:
    _registry = {
        "email": EmailChannel,
        "sms": SmsChannel,
    }

    @classmethod
    def create(cls, name: str):
        if name not in cls._registry:
            raise ValueError(f"Unknown channel: {name}")
        return cls._registry[name]()