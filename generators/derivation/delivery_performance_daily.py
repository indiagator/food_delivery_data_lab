import pandas as pd

def derive_delivery_performance_daily(orders_df):
    orders_df["date"] = orders_df["order_time"].dt.date
    orders_df["is_late"] = orders_df["delivery_delay_mins"] > 5
    orders_df["is_peak"] = orders_df["traffic_level"] == "high"

    daily = (
        orders_df
        .groupby(["date", "city"])
        .agg(
            total_orders=("order_id", "count"),
            avg_expected_time=("expected_delivery_time_mins", "mean"),
            avg_actual_time=("actual_delivery_time_mins", "mean"),
            avg_delay=("delivery_delay_mins", "mean"),
            pct_late_orders=("is_late", "mean"),
            peak_hour_ratio=("is_peak", "mean")
        )
        .reset_index()
    )

    daily["pct_late_orders"] = (daily["pct_late_orders"] * 100).round(2)
    return daily
