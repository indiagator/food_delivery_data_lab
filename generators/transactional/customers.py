import pandas as pd
from faker import Faker
import uuid
from utils.config import NUM_CUSTOMERS, CITIES, RANDOM_SEED

fake = Faker()
Faker.seed(RANDOM_SEED)

def generate_customers():
    customers = []

    for _ in range(NUM_CUSTOMERS):
        customers.append({
            "customer_id": str(uuid.uuid4()),
            "name": fake.name(),
            "city": fake.random_element(CITIES),
            "signup_date": fake.date_between(start_date="-1y", end_date="today"),
            "loyalty_tier": fake.random_element(["bronze", "silver", "gold"])
        })

    return pd.DataFrame(customers)
