import time
import json
import pandas as pd
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from src.utils.redis_client import get_redis_client

def run_producer():
    redis = get_redis_client()
    data_path = "data/synthetic_transactions.csv"
    if not os.path.exists(data_path):
        return
    
    df = pd.read_csv(data_path)
    for _, row in df.iterrows():
        transaction = row.to_dict()
        try:
            payload = {k: str(v) for k, v in transaction.items()}
            redis.xadd("transactions_stream", "*", payload)
            time.sleep(1) 
        except Exception:
            break

if __name__ == "__main__":
    run_producer()
