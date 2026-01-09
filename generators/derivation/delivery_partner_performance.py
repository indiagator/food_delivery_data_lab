def derive_partner_performance(orders_df, partners_df):
    merged = orders_df.merge(
        partners_df,
        on="delivery_id",
        how="left",
        suffixes=("_order", "_partner")
    )

    perf = (
        merged
        .groupby(
            ["delivery_id", "city_partner", "experience_level"]
        )
        .agg(
            avg_delay=("delivery_delay_mins", "mean"),
            delay_variance=("delivery_delay_mins", "var"),
            late_ratio=("delivery_delay_mins", lambda x: (x > 5).mean())
        )
        .reset_index()
    )

    perf["late_ratio"] = (perf["late_ratio"] * 100).round(2)
    return perf
