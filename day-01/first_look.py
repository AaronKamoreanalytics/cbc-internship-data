# day-01/first_look.py  - run:  python day-01/first_look.py
import pandas as pd

df = pd.read_csv("data/sales_raw.csv")
print("Rows:", len(df), "| Columns:", len(df.columns))
print(df.head(5).to_string(index=False))
print("\nColumn types:")
print(df.dtypes.to_string())
print("\nProducts:", df["product"].nunique(), "| Cities:", ", ".join(sorted(df["city"].unique())))
