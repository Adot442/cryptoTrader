import requests
import pandas as pd

symbol = "BTCUSDT"
interval = "1h"

url = "https://api.binance.us/api/v3/klines"

bitcoin = "BTCUSDT"
etherium = "ETHUSDT"
solana = "SOLUSDT"

symbols = [bitcoin, etherium, solana]

for i in symbols:
    params = {
        "symbol": i,
        "interval": interval,
        "limit": 1000
    }

    r = requests.get(url, params=params)
    data = r.json()

    print(data)

    cols = [
        "open_time","open","high","low","close","volume",
        "close_time","qav","num_trades",
        "taker_base_vol","taker_quote_vol","ignore"
    ]

    df = pd.DataFrame(data, columns=cols)
    df["open_time"] = pd.to_datetime(df["open_time"], unit="ms")

    df.to_csv(f"{i}_1h.csv", index=False)
