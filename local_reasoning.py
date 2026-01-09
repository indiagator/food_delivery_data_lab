import os
import pandas as pd

from views.city_delivery_health import v_city_delivery_health
from views.partner_fairness import v_partner_fairness
from views.kitchen_stress import v_kitchen_stress
from views.exec_summary import v_exec_summary

# -------------------------------------------------
# Ensure output directory exists
# -------------------------------------------------
os.makedirs("data/views", exist_ok=True)

# -------------------------------------------------
# Load derived tables
# -------------------------------------------------
delivery_daily = pd.read_parquet(
    "data/derived/delivery_performance_daily/delivery_performance_daily.parquet"
)

partner_perf = pd.read_parquet(
    "data/derived/delivery_partner_performance/delivery_partner_performance.parquet"
)

kitchen_perf = pd.read_parquet(
    "data/derived/kitchen_load_and_delay/kitchen_load_and_delay.parquet"
)

# -------------------------------------------------
# Build semantic views (local Athena parity)
# -------------------------------------------------
city_view = v_city_delivery_health(delivery_daily)
partner_view = v_partner_fairness(partner_perf)
kitchen_view = v_kitchen_stress(kitchen_perf)

exec_view = v_exec_summary(
    city_view,
    partner_view,
    kitchen_view
)

# -------------------------------------------------
# Persist views (materialized semantics)
# -------------------------------------------------
city_view.to_parquet(
    "data/views/v_city_delivery_health.parquet",
    index=False
)

partner_view.to_parquet(
    "data/views/v_partner_fairness.parquet",
    index=False
)

kitchen_view.to_parquet(
    "data/views/v_kitchen_stress.parquet",
    index=False
)

exec_view.to_parquet(
    "data/views/v_exec_summary.parquet",
    index=False
)

# -------------------------------------------------
# Quick inspection
# -------------------------------------------------
print("=== Executive Summary (Sample) ===")
print(exec_view.head())

# -------------------------------------------------
# Export clean text for Bedrock (NO UI garbage)
# -------------------------------------------------

def export_for_bedrock(df: pd.DataFrame, path: str):
    df.to_csv(
        path,
        index=False,
        float_format="%.2f"
    )

    with open(path.replace(".csv", ".md"), "w") as f:
        f.write(df.to_markdown(index=False))


export_for_bedrock(
    exec_view,
    "data/views/v_exec_summary.csv"
)

export_for_bedrock(
    city_view,
    "data/views/v_city_delivery_health.csv"
)

export_for_bedrock(
    partner_view,
    "data/views/v_partner_fairness.csv"
)

export_for_bedrock(
    kitchen_view,
    "data/views/v_kitchen_stress.csv"
)

