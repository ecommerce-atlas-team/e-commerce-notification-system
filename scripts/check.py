import pandas as pd

df = pd.read_csv("data/processed/orders_merged.csv")
print("shape:", df.shape)
print("unique orders:", df["order_id"].nunique())
print()
print(df["order_status"].value_counts())
print()
nulls = df.isna().sum()
print(nulls[nulls > 0])