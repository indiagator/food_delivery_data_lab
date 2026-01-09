import pandas as pd
from faker import Faker
import uuid
from utils.config import NUM_KITCHENS, CITIES, RANDOM_SEED

fake = Faker()
Faker.seed(RANDOM_SEED)

CUISINES = [
    "North Indian",
    "South Indian",
    "Chinese",
    "Italian",
    "Continental",
    "Street Food"
]

def generate_kitchens():
    kitchens = []

    for _ in range(NUM_KITCHENS):
        kitchens.append({
            "kitchen_id": str(uuid.uuid4()),
            "name": f"{fake.company()} Kitchen",
            "city": fake.random_element(CITIES),
            "cuisine": fake.random_element(CUISINES),
            "base_prep_time_mins": fake.random_int(min=10, max=35),
            "baseline_rating": round(fake.random.uniform(3.5, 4.8), 2)
        })

    return pd.DataFrame(kitchens)
