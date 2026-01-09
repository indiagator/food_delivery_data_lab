import pandas as pd

def v_partner_fairness(partner_perf_df: pd.DataFrame) -> pd.DataFrame:
    return (
        partner_perf_df
        .groupby("experience_level")
        .agg(
            partner_count=("delivery_id", "nunique"),
            avg_delay=("avg_delay", "mean"),
            delay_variance=("delay_variance", "mean"),
            avg_late_pct=("late_ratio", "mean")
        )
        .reset_index()
        .round(2)
    )
