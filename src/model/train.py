import pandas as pd
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from src.utils.redis_client import get_redis_client

def train_fraud_model():
    data_path = "data/synthetic_transactions.csv"
    if not os.path.exists(data_path):
        return
    
    df = pd.read_csv(data_path)
    X = df.drop(columns=["transaction_id", "user_id", "is_fraud"])
    y = df["is_fraud"]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    model = xgb.XGBClassifier(
        n_estimators=100,
        max_depth=4,
        learning_rate=0.1,
        scale_pos_weight=15, 
        use_label_encoder=False,
        eval_metric='logloss'
    )
    
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    print(classification_report(y_test, y_pred))
    
    os.makedirs("src/model", exist_ok=True)
    model.save_model("src/model/sentinel_model.json")

if __name__ == "__main__":
    train_fraud_model()
