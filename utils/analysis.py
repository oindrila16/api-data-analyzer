import pandas as pd

def crypto_df(data):
    if not data or not isinstance(data, list):
        return pd.DataFrame(columns=["name", "current_price", "market_cap", "price_change_percentage_24h"])

    df = pd.DataFrame(data)
    columns = [
        "name",
        "current_price",
        "market_cap",
        "price_change_percentage_24h"
    ]

    # Prevent KeyError by guaranteeing all required columns exist in the DataFrame
    for col in columns:
        if col not in df.columns:
            df[col] = None

    return df[columns]