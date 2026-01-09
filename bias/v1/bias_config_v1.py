# bias/bias_config_v1.py

"""
Bias knobs for the food delivery simulation.

These biases are DELIBERATE and used to test whether
analytics, ML, and AI systems can surface and explain them.
"""

# 1️⃣ City-level operational bias
CITY_DELAY_BIAS = {
    "Bangalore": 1.15,   # chronic traffic underestimation
    "Delhi": 1.05,
    "Mumbai": 1.10,
    "Hyderabad": 0.95    # over-optimistic expectations
}

# 2️⃣ Experience unfairness bias
EXPERIENCE_RATING_BIAS = {
    "new": -0.2,          # harsher ratings
    "experienced": 0.0,
    "veteran": +0.1
}

# 3️⃣ Peak-hour penalty amplification
PEAK_HOUR_PENALTY = 1.10

# 4️⃣ Customer perception bias
LOYALTY_COMPLAINT_BIAS = {
    "bronze": 1.0,
    "silver": 1.1,
    "gold": 1.25   # higher expectations → harsher judgment
}

# 5️⃣ Kitchen reputation inertia
KITCHEN_REPUTATION_INERTIA = 0.85
