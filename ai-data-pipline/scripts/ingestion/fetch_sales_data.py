import requests
import pandas as pd
import datetime
import os

# Create folder if not exists
os.makedirs("data/raw", exist_ok=True)

API_URL = "https://dummyjson.com/products"

try:
    response = requests.get(API_URL)
    response.raise_for_status()
    data = response.json()['products']

    df = pd.DataFrame(data)
    filename = f"data/raw/sales_{datetime.date.today()}.csv"
    df.to_csv(filename, index=False)

    print(f"[INFO] Data saved to {filename}")

except Exception as e:
    print(f"[ERROR] {e}")
