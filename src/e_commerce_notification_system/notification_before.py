class NotificationService:
    def send(self, channel, recipient, order_id, event):
        # 1. build the message
        if event == "order_confirmation":
            message = f"Your order {order_id} is confirmed."
        elif event == "payment_received":
            message = f"Payment for order {order_id} was received."
        elif event == "promotion":
            message = "A new promotion is available!"
        else:
            raise ValueError(f"Unknown event: {event}")

        # 2. send the message
        if channel == "email":
            print(f"[EMAIL to {recipient}] {message}")
        elif channel == "sms":
            print(f"[SMS to {recipient}] {message}")
        else:
            raise ValueError(f"Unknown channel: {channel}")

        # 3. log the delivery
        with open("delivery_log.txt", "a") as f:
            f.write(f"{channel} | {recipient} | {event} | sent\n")


if __name__ == "__main__":
    service = NotificationService()
    service.send("email", "a@example.com", 101, "order_confirmation")
    service.send("sms", "0912345678", 101, "payment_received")