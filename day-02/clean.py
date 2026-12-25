# day-02/clean.py  - run:  python day-02/clean.py
import pandas as pd

df = pd.read_csv("data/sales_raw.csv")
log = [f"Start: {len(df)} rows"]

dups = int(df.duplicated().sum())
df = df.drop_duplicates()
log.append(f"Dropped {dups} duplicate rows")

missing = int(df["price"].isna().sum())
df["price"] = df.groupby("product")["price"].transform(lambda s: s.fillna(s.median()))   # median price of the same product
log.append(f"Filled {missing} missing prices with that product's median price")

df["date"] = pd.to_datetime(df["date"])
df["revenue"] = df["qty"] * df["price"]
log.append(f"End: {len(df)} rows, date is now {df['date'].dtype}, added revenue")

df.to_csv("data/sales_clean.csv", index=False)
print("\n".join(log))
print("Total revenue: Rs", f"{df['revenue'].sum():,.0f}")
