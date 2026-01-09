import pandas as pd

def v_exec_summary(city_df, partner_df, kitchen_df) -> pd.DataFrame:
    exec_df = (
        city_df
        .merge(kitchen_df, on="city", how="left")
        .assign(key=1)
        .merge(
            partner_df.assign(key=1),
            on="key",
            how="left"
        )
        .drop(columns=["key"])
    )

    return exec_df
