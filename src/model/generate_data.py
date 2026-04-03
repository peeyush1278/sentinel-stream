import pandas as pd
import numpy as np
import os

def generate_synthetic_fraud_data(n_samples=10000, fraud_rate=0.05):
    np.random.seed(42)
    data = {
        "transaction_id": range(n_samples),
        "user_id": np.random.randint(100, 5000, n_samples),
        "amount": np.random.exponential(100, n_samples),
        "hour": np.random.randint(0, 24, n_samples),
        "day_of_week": np.random.randint(0, 7, n_samples),
        "user_history_count": np.random.poisson(5, n_samples),
        "location_score": np.random.uniform(0, 1, n_samples),
        "is_fraud": 0
    }
    df = pd.DataFrame(data)
    fraud_idx = df.sample(int(n_samples * fraud_rate)).index
    df.loc[fraud_idx, "is_fraud"] = 1
    df.loc[(df["hour"] < 4) & (df["is_fraud"] == 1), "amount"] *= 1.5
    df.loc[(df["user_history_count"] < 2) & (df.index.isin(fraud_idx)), "location_score"] += 0.2
    os.makedirs("data", exist_ok=True)
    df.to_csv("data/synthetic_transactions.csv", index=False)

if __name__ == "__main__":
    generate_synthetic_fraud_data()
