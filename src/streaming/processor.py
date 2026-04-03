import time
import pandas as pd
import xgboost as xgb
import json
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from src.utils.redis_client import get_redis_client

def run_processor():
    redis = get_redis_client()
    model_path = "src/model/sentinel_model.json"
    if not os.path.exists(model_path):
        return
        
    model = xgb.XGBClassifier()
    model.load_model(model_path)
    last_id = "0-0" 
    try:
        while True:
            streams = redis.xread({"transactions_stream": last_id}, count=5)
            if not streams:
                time.sleep(0.5)
                continue
            for stream_name, messages in streams:
                for msg_id, fields_list in messages:
                    fields = dict(zip(fields_list[::2], fields_list[1::2]))
                    try:
                        record = {k: float(v) for k, v in fields.items() if k in 
                                 ['amount', 'hour', 'day_of_week', 'user_history_count', 'location_score']}
                        X = pd.DataFrame([record])
                        prob = model.predict_proba(X)[0][1]
                        is_fraud_detected = prob > 0.5
                        result = {
                            "transaction_id": fields.get("transaction_id"),
                            "amount": fields.get("amount"),
                            "is_fraud_ground_truth": fields.get("is_fraud"),
                            "fraud_probability": round(float(prob), 4),
                            "is_fraud_detected": bool(is_fraud_detected),
                            "timestamp": time.time()
                        }
                        redis.lpush("fraud_results", json.dumps(result))
                        redis.ltrim("fraud_results", 0, 99)
                    except Exception:
                        pass
                    last_id = msg_id
    except KeyboardInterrupt:
        pass

if __name__ == "__main__":
    run_processor()
