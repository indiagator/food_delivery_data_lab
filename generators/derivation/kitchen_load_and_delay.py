def derive_kitchen_performance(orders_df, kitchens_df):
    merged = orders_df.merge(
        kitchens_df,
        on="kitchen_id",
        how="left",
        suffixes=("_order", "_kitchen")
    )

    kitchen_perf = (
        merged
        .groupby(["kitchen_id", "city_kitchen"])
        .agg(
            orders_handled=("order_id", "count"),
            avg_delay=("delivery_delay_mins", "mean"),
            peak_hour_load=("traffic_level", lambda x: (x == "high").mean())
        )
        .reset_index()
    )

    kitchen_perf["peak_hour_load"] = (
        kitchen_perf["peak_hour_load"] * 100
    ).round(2)

    return kitchen_perf
