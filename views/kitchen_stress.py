import pandas as pd

def v_kitchen_stress(kitchen_perf_df: pd.DataFrame) -> pd.DataFrame:
    return (
        kitchen_perf_df
        .groupby("city_kitchen")
        .agg(
            kitchen_count=("kitchen_id", "nunique"),
            avg_orders_per_kitchen=("orders_handled", "mean"),
            avg_delay=("avg_delay", "mean"),
            peak_load_pct=("peak_hour_load", "mean")
        )
        .reset_index()
        .rename(columns={"city_kitchen": "city"})
        .round(2)
    )
