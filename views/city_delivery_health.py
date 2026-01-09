import pandas as pd

def v_city_delivery_health(delivery_daily_df: pd.DataFrame) -> pd.DataFrame:
    return (
        delivery_daily_df
        .groupby("city")
        .agg(
            days_observed=("date", "count"),
            avg_expected_time=("avg_expected_time", "mean"),
            avg_actual_time=("avg_actual_time", "mean"),
            avg_delay=("avg_delay", "mean"),
            avg_late_pct=("pct_late_orders", "mean"),
            peak_hour_intensity=("peak_hour_ratio", "mean")
        )
        .reset_index()
        .round(2)
    )
