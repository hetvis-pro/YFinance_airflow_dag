from datetime import datetime
import pandas as pd
import s3fs
import yfinance as yf
import boto3
from io import StringIO



def run_crypto_etl():
    print("Fetching Bitcoin historical market data...")

    # Pull last 7 days of Bitcoin data at 1-hour intervals
    btc = yf.Ticker("BTC-USD")
    df_raw = btc.history(period="7d", interval="1h")

    if df_raw.empty:
        print("No market data returned.")
        return

    # Flatten the index and isolate columns to build your clean data schema
    df_raw = df_raw.reset_index()
    refined_list = []

    for index, row in df_raw.iterrows():
        refined_list.append(
            {
                "asset": "Bitcoin",
                "timestamp": str(row["Datetime"]),
                "open_price": round(row["Open"], 2),
                "close_price": round(row["Close"], 2),
                "volume": int(row["Volume"]),
            }
        )

    df = pd.DataFrame(refined_list)

    # Save locally
    df.to_csv("bitcoin_data.csv", index=False)
    print("Saved locally to bitcoin_data.csv")

    # bucket_name = "yfinance-airflow-bucket"


    # csv_buffer = StringIO()
    # df.to_csv(csv_buffer, index=False)

    # s3 = boto3.client("s3")
    # s3.put_object(
    #     Bucket=bucket_name,
    #     Key="bitcoin_data.csv",
    #     Body=csv_buffer.getvalue()
    # )