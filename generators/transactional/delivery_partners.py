import pandas as pd
from faker import Faker
import uuid
from utils.config import NUM_DELIVERY_PARTNERS, CITIES, RANDOM_SEED

fake = Faker()
Faker.seed(RANDOM_SEED)

def generate_delivery_partners():
    partners = []

    for _ in range(NUM_DELIVERY_PARTNERS):
        experience_level = fake.random_element(
            ["new", "experienced", "veteran"]
        )

        reliability_score = {
            "new": fake.random.uniform(0.85, 0.92),
            "experienced": fake.random.uniform(0.90, 0.97),
            "veteran": fake.random.uniform(0.94, 0.99)
        }[experience_level]

        partners.append({
            "delivery_id": str(uuid.uuid4()),
            "name": fake.name(),
            "city": fake.random_element(CITIES),
            "experience_level": experience_level,
            "reliability_score": round(reliability_score, 2)
        })

    return pd.DataFrame(partners)
