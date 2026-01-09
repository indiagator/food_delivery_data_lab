import pandas as pd
import uuid
import random
from datetime import timedelta
from utils.config import TIME_GRANULARITY


from utils.config import (
    NUM_ORDERS,
    START_DATE,
    END_DATE,
    CITY_BASE_TIME,
    TRAFFIC_MULTIPLIER,
    traffic_level_by_hour
)

from v1.bias_config_v1 import (
    CITY_DELAY_BIAS,
    PEAK_HOUR_PENALTY
)


def generate_orders(customers, kitchens, partners):
    orders = []
    delivery_events = []

    date_range = pd.date_range(START_DATE, END_DATE, freq=TIME_GRANULARITY)

    for _ in range(NUM_ORDERS):
        customer = customers.sample(1).iloc[0]
        kitchen = (
            kitchens[kitchens.city == customer.city]
            .sample(1)
            .iloc[0]
        )

        partner = (
            partners[partners.city == customer.city]
            .sample(1)
            .iloc[0]
        )

        assert (
                customer.city == partner.city == kitchen.city
        ), "City mismatch detected in order assignment"

        order_time = random.choice(date_range)
        hour = order_time.hour
        traffic = traffic_level_by_hour(hour)

        expected_delivery_time = (
                CITY_BASE_TIME[customer.city]
                * TRAFFIC_MULTIPLIER[traffic]
                * CITY_DELAY_BIAS.get(customer.city, 1.0)
        )

        if traffic == "high":
            expected_delivery_time *= PEAK_HOUR_PENALTY

        # Reliability reduces variance, not baseline
        noise = random.uniform(-0.15, 0.35)
        reliability_effect = (1 - partner.reliability_score)

        actual_delivery_time = expected_delivery_time * (
            1 + noise + reliability_effect
        )

        delivery_delay = actual_delivery_time - expected_delivery_time

        order_id = str(uuid.uuid4())

        orders.append({
            "order_id": order_id,
            "customer_id": customer.customer_id,
            "kitchen_id": kitchen.kitchen_id,
            "delivery_id": partner.delivery_id,
            "city": customer.city,
            "order_time": order_time,
            "traffic_level": traffic,
            "expected_delivery_time_mins": round(expected_delivery_time, 1),
            "actual_delivery_time_mins": round(actual_delivery_time, 1),
            "delivery_delay_mins": round(delivery_delay, 1)
        })

        # Delivery events (simplified)
        delivery_events.extend([
            {
                "event_id": str(uuid.uuid4()),
                "order_id": order_id,
                "delivery_id": partner.delivery_id,
                "event_type": "assigned",
                "event_time": order_time
            },
            {
                "event_id": str(uuid.uuid4()),
                "order_id": order_id,
                "delivery_id": partner.delivery_id,
                "event_type": "picked_up",
                "event_time": order_time + timedelta(minutes=10)
            },
            {
                "event_id": str(uuid.uuid4()),
                "order_id": order_id,
                "delivery_id": partner.delivery_id,
                "event_type": "delivered",
                "event_time": order_time + timedelta(minutes=actual_delivery_time)
            }
        ])

    return (
        pd.DataFrame(orders),
        pd.DataFrame(delivery_events)
    )
