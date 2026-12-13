TEMPLATES = {
    "confirmed": "Your order {order_id} is confirmed.",
    "shipped": "Your order {order_id} has been shipped.",
    "delivered": "Your order {order_id} has been delivered.",
    "canceled": "Your order {order_id} was canceled.",
}


def build_message(status, order_id):
    return TEMPLATES[status].format(order_id=order_id)
