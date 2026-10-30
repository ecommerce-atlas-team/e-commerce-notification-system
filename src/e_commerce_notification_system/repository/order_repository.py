from pathlib import Path

import pandas as pd

from e_commerce_notification_system.model.order import Order

class OrderRepository:
    def __init__(self, csv_path="data/processed/orders_merged.csv"):
        self.csv_path = Path(csv_path)

    def get_all(self):
        df = pd.read_csv(self.csv_path)

        # one order has many item rows, so collapse to one row per order
        grouped = df.groupby("order_id", as_index=False).agg(
            customer_id=("customer_id", "first"),
            customer_city=("customer_city", "first"),
            customer_state=("customer_state", "first"),
            order_status=("order_status", "first"),
            purchase_timestamp=("order_purchase_timestamp", "first"),
delivered_customer_date=("order_delivered_customer_date", "first"),
            total_price=("price", "sum"),
            payment_type=("payment_type", "first"),
            review_score=("review_score", "first"),
        )
        
        grouped = grouped.astype(object).where(grouped.notna(), None)
        return [Order(**row) for row in grouped.to_dict("records")]
    def get_by_status(self, status):
        return [o for o in self.get_all() if o.order_status == status]