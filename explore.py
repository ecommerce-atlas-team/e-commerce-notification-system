import pandas as pd
from pathlib import Path

for f in sorted(Path("data").glob("*.csv")):
    df = pd.read_csv(f)
    print(f"\n=== {f.name} ===")
    print("shape:", df.shape)
    nulls = df.isna().sum()
    print("nulls:\n", nulls[nulls > 0])
    print("duplicates:", df.duplicated().sum())