# utils/config.py
import random

NUM_CUSTOMERS = 2000
NUM_KITCHENS = 50
NUM_DELIVERY_PARTNERS = 120
NUM_ORDERS = 30000

CITIES = ["Bangalore", "Delhi", "Mumbai", "Hyderabad"]

START_DATE = "2026-01-01"
END_DATE = "2026-03-31"

RANDOM_SEED = 42

TIME_GRANULARITY = "min"



CITY_BASE_TIME = {
    "Bangalore": 35,
    "Delhi": 30,
    "Mumbai": 32,
    "Hyderabad": 28
}

TRAFFIC_BY_HOUR = {
    "low": list(range(0, 7)) + list(range(22, 24)),
    "normal": list(range(7, 17)),
    "high": list(range(17, 22))
}

TRAFFIC_MULTIPLIER = {
    "low": 0.9,
    "normal": 1.0,
    "high": 1.25
}

def traffic_level_by_hour(hour):
    if hour in TRAFFIC_BY_HOUR["low"]:
        return "low"
    elif hour in TRAFFIC_BY_HOUR["high"]:
        return "high"
    return "normal"

