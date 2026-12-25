# day-03/sql_basics.py  - run:  python day-03/sql_basics.py   (uses data/sales_clean.csv from Day 2)
import sqlite3
import pandas as pd

con = sqlite3.connect("data/sales.db")
pd.read_csv("data/sales_clean.csv").to_sql("sales", con, if_exists="replace", index=False)

print("Orders:", con.execute("SELECT COUNT(*) FROM sales").fetchone()[0])
print("\nTop 5 products by revenue:")
for product, rev in con.execute("SELECT product, SUM(revenue) FROM sales GROUP BY product ORDER BY 2 DESC LIMIT 5"):
    print(f"  {product:14} Rs {rev:>10,.0f}")
print("\nOrders in Chennai with qty 5 or more:",
      con.execute("SELECT COUNT(*) FROM sales WHERE city = 'Chennai' AND qty >= 5").fetchone()[0])
