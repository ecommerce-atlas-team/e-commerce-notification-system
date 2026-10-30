import pandas as pd
from pathlib import Path

raw = Path("data")
proc = Path("data/processed")

# load
orders = pd.read_csv(proc / "orders_clean.csv")
customers = pd.read_csv(raw / "olist_customers_dataset.csv")
print("orders:", orders.shape)

# 1. orders + customers (one customer per order)
df = orders.merge(customers, on="customer_id", how="left")
print("after customers:", df.shape)

# 2. + order_items (one order can have many items)
items = pd.read_csv(raw / "olist_order_items_dataset.csv")
print("items:", items.shape)
df = df.merge(items, on="order_id", how="left")
print("after items:", df.shape)

# 3. + products (clean) + English category name
products = pd.read_csv(proc / "products_clean.csv")
translation = pd.read_csv(proc / "translation_clean.csv")
products = products.merge(translation, on="product_category_name", how="left")
products["product_category_name_english"] = products["product_category_name_english"].fillna("unknown")
print("products:", products.shape)
df = df.merge(products, on="product_id", how="left")
print("after products:", df.shape)

# 4. + sellers
sellers = pd.read_csv(raw / "olist_sellers_dataset.csv")
print("sellers:", sellers.shape)
df = df.merge(sellers, on="seller_id", how="left")
print("after sellers:", df.shape)

# 5. + payments (aggregate per order first)
pay = pd.read_csv(raw / "olist_order_payments_dataset.csv")
print("payments:", pay.shape)
pay_agg = pay.groupby("order_id").agg(
    payment_value=("payment_value", "sum"),
    payment_installments=("payment_installments", "max"),
    payment_type=("payment_type", "first"),
).reset_index()
print("payments agg:", pay_agg.shape)
df = df.merge(pay_agg, on="order_id", how="left")
print("after payments:", df.shape)

# 6. + reviews (aggregate per order first)
rev = pd.read_csv(proc / "reviews_clean.csv")
print("reviews:", rev.shape)
rev_agg = rev.groupby("order_id").agg(
    review_score=("review_score", "mean"),
    review_creation_date=("review_creation_date", "max"),
).reset_index()
print("reviews agg:", rev_agg.shape)
df = df.merge(rev_agg, on="order_id", how="left")
print("after reviews:", df.shape)

df.to_csv(proc / "orders_merged.csv", index=False)