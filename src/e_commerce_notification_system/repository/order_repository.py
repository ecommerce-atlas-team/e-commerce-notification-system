from pathlib import Path

import pandas as pd

from e_commerce_notification_system.model.order import Order

# orders_merged.csv is built locally by merge.py and is too large for Git,
# so fall back to the committed orders_clean.csv.
MERGED = Path("data/processed/orders_merged.csv")
CLEAN = Path("data/processed/orders_clean.csv")


class OrderRepository:
    def __init__(self, csv_path=None):
        self.csv_path = Path(csv_path) if csv_path else (MERGED if MERGED.exists() else CLEAN)
        self._orders = None  # loaded once, then reused

    def get_all(self):
        if self._orders is None:
            self._orders = self._load()
        return list(self._orders.values())

    def get_by_id(self, order_id):
        self.get_all()
        return self._orders.get(order_id)

    def get_by_status(self, status):
        return [o for o in self.get_all() if o.order_status == status]

    def _load(self):
        df = pd.read_csv(self.csv_path)
        # columns that only exist in the merged file
        for column in ("customer_city", "customer_state", "price",
                       "payment_type", "review_score"):
            if column not in df:
                df[column] = None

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
        return {row["order_id"]: Order(**row) for row in grouped.to_dict("records")}
