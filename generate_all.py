import os
import pandas as pd

from transactional.orders_v1 import generate_orders

# -----------------------------
# Paths (single source of truth)
# -----------------------------
CUSTOMERS_PATH = "data/raw/customers/customers.parquet"
KITCHENS_PATH = "data/raw/kitchens/kitchens.parquet"
PARTNERS_PATH = "data/raw/delivery_partners/delivery_partners.parquet"

ORDERS_PATH = "data/raw/orders/orders.parquet"
DELIVERY_EVENTS_PATH = "data/raw/delivery_events/delivery_events.parquet"

# -----------------------------
# Load existing entity data
# -----------------------------
customers = pd.read_parquet(CUSTOMERS_PATH)
kitchens = pd.read_parquet(KITCHENS_PATH)
partners = pd.read_parquet(PARTNERS_PATH)

print(f"Loaded {len(customers)} customers")
print(f"Loaded {len(kitchens)} kitchens")
print(f"Loaded {len(partners)} delivery partners")

# -----------------------------
# Generate time-based data
# -----------------------------
orders, delivery_events = generate_orders(
    customers=customers,
    kitchens=kitchens,
    partners=partners
)

# -----------------------------
# Ensure output directories
# -----------------------------
os.makedirs("data/raw/orders", exist_ok=True)
os.makedirs("data/raw/delivery_events", exist_ok=True)

# -----------------------------
# OVERWRITE old generated data
# -----------------------------
orders.to_parquet(ORDERS_PATH, index=False)
delivery_events.to_parquet(DELIVERY_EVENTS_PATH, index=False)

print(f"Generated {len(orders)} orders")
print(f"Generated {len(delivery_events)} delivery events")
print("Orders and delivery events overwritten successfully.")

assert os.path.exists(CUSTOMERS_PATH), "Customers not found"
assert os.path.exists(KITCHENS_PATH), "Kitchens not found"
assert os.path.exists(PARTNERS_PATH), "Delivery partners not found"

