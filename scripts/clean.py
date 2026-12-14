import pandas as pd
from pathlib import Path

raw = Path("data")
out = Path("data/processed")
out.mkdir(parents=True, exist_ok=True)

# 1. geolocation: drop duplicates
geo = pd.read_csv(raw / "olist_geolocation_dataset.csv")
geo = geo.drop_duplicates()
print("geolocation:", geo.shape)
geo.to_csv(out / "geolocation_clean.csv", index=False)

# 2. products: fill missing category, drop rows with missing weight
prod = pd.read_csv(raw / "olist_products_dataset.csv")
prod["product_category_name"] = prod["product_category_name"].fillna("unknown")
prod = prod.dropna(subset=["product_weight_g"])
print("products:", prod.shape)
prod.to_csv(out / "products_clean.csv", index=False)

# 3. orders: convert timestamp columns to datetime
orders = pd.read_csv(raw / "olist_orders_dataset.csv")
date_cols = [c for c in orders.columns if c.endswith(("_at", "_date"))]
for c in date_cols:
    orders[c] = pd.to_datetime(orders[c])
print("orders:", orders.shape)
orders.to_csv(out / "orders_clean.csv", index=False)

# 4. reviews: keep only needed columns
rev = pd.read_csv(raw / "olist_order_reviews_dataset.csv") 
rev = rev[["review_id", "order_id", "review_score", "review_creation_date"]] 
rev["review_creation_date"] = pd.to_datetime(rev["review_creation_date"])
print("reviews:", rev.shape) 
rev.to_csv(out / "reviews_clean.csv", index=False)

# 5. translation: copy as is
trans = pd.read_csv(raw / "product_category_name_translation.csv") 
print("translation:", trans.shape) 
trans.to_csv(out / "translation_clean.csv", index=False)