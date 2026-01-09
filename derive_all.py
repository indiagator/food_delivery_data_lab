import os
import pandas as pd

from generators.derivation.delivery_performance_daily import derive_delivery_performance_daily
from generators.derivation.delivery_partner_performance import derive_partner_performance
from generators.derivation.kitchen_load_and_delay import derive_kitchen_performance

os.makedirs("data/derived", exist_ok=True)

orders = pd.read_parquet("data/raw/orders/orders.parquet")
partners = pd.read_parquet("data/raw/delivery_partners/delivery_partners.parquet")
kitchens = pd.read_parquet("data/raw/kitchens/kitchens.parquet")

delivery_daily = derive_delivery_performance_daily(orders)
partner_perf = derive_partner_performance(orders, partners)
kitchen_perf = derive_kitchen_performance(orders, kitchens)

delivery_daily.to_parquet(
    "data/derived/delivery_performance_daily.parquet",
    index=False
)
partner_perf.to_parquet(
    "data/derived/delivery_partner_performance.parquet",
    index=False
)
kitchen_perf.to_parquet(
    "data/derived/kitchen_load_and_delay.parquet",
    index=False
)

print("Derived analytics tables generated.")
