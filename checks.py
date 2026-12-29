"""Reproduces the README figures from the raw CSVs.
Usage: python checks.py <folder containing the MavenMarket_*.csv files>"""
import sys
from pathlib import Path
import pandas as pd

d = Path(sys.argv[1])
read = lambda n: pd.read_csv(d / f"MavenMarket_{n}.csv")
P, C, S, R = map(read, ["Products", "Customers", "Stores", "Returns_1997-1998"])
T = pd.concat([read("Transactions_1997"), read("Transactions_1998")])
T["date"] = pd.to_datetime(T.transaction_date)
R["year"] = pd.to_datetime(R.return_date).dt.year
T["year"] = T.date.dt.year
T = (T.merge(P, on="product_id").merge(S, on="store_id")
      .merge(C[["customer_id", "member_card"]], on="customer_id"))
T["revenue"] = T.quantity * T.product_retail_price
T["profit"] = T.quantity * (T.product_retail_price - T.product_cost)

y = T.groupby("year")[["revenue", "profit", "quantity"]].sum()
y["margin"] = y.profit / y.revenue
y["return_rate"] = R.groupby("year").quantity.sum() / y.quantity
print(y, "\n")

c = T.groupby(["year", "store_country"]).agg(
    revenue=("revenue", "sum"), stores=("store_id", "nunique"),
    customers=("customer_id", "nunique"))
c["per_store"] = c.revenue / c.stores
c["per_customer"] = c.revenue / c.customers
print(c, "\n")

a = set(T[T.year == 1997].customer_id)
b = set(T[T.year == 1998].customer_id)
print("1997 customers who bought again in 1998:", len(a & b), "of", len(a))

m = T.groupby(T.date.dt.to_period("M")).revenue.sum()
for year in (1997, 1998):
    x = m[m.index.year == year]
    print(year, "Nov-Dec vs Jan-Oct monthly average:", f"{x[10:].mean() / x[:10].mean() - 1:+.1%}")
print("Months beating previous month +5%:", int((m > m.shift() * 1.05).sum()), "of", len(m) - 1)

g = T.groupby(["year", "store_country", "member_card"]).agg(
    revenue=("revenue", "sum"), customers=("customer_id", "nunique"))
print((g.revenue / g.customers).round(1), "\n")

none = S[~S.store_id.isin(R.store_id)]
print("Stores with no return records:\n", none[["store_name", "store_type", "store_country"]])

names = ["Horatio", "Nationeel", "Tri-State"]
sold = T.groupby(["year", "product_brand"]).quantity.sum()
ret = R.merge(P, on="product_id").groupby(["year", "product_brand"]).quantity.sum()
print((ret / sold).loc[:, names])
