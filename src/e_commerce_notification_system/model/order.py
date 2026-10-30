from dataclasses import dataclass
from typing import Optional

@dataclass
class Order:
    order_id: str
    customer_id: str
    customer_city: str
    customer_state: str
    order_status: str
    purchase_timestamp: Optional[str]
    delivered_customer_date: Optional[str]
    total_price: float
    payment_type: Optional[str]
    review_score: Optional[float]