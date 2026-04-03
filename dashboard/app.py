import streamlit as st
import pandas as pd
import json
import time
import sys
import os
import plotly.express as px

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.utils.redis_client import get_redis_client

st.set_page_config(page_title="SentinelStream Dashboard", layout="wide")
st.title("🛡️ SentinelStream: Real-time Fraud Monitor")
st.markdown("Watching transactions from Redis Stream in real-time...")

if "data" not in st.session_state:
    st.session_state.data = []

def poll_results():
    try:
        redis = get_redis_client()
        results = redis.lrange("fraud_results", 0, 19)
        if results:
            parsed = [json.loads(r) for r in results]
            st.session_state.data = parsed
    except Exception as e:
        st.error(f"Redis Connection Error: {e}")

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Live Activity Feed")
    placeholder = st.empty()

with col2:
    st.subheader("Alert Metrics")
    alert_placeholder = st.empty()

while True:
    poll_results()
    if st.session_state.data:
        df = pd.DataFrame(st.session_state.data)
        with placeholder.container():
            st.dataframe(
                df[["transaction_id", "amount", "fraud_probability", "is_fraud_detected", "is_fraud_ground_truth"]],
                use_container_width=True,
                height=400
            )

        with alert_placeholder.container():
            fraud_count = df["is_fraud_detected"].sum()
            total_count = len(df)
            fraud_rate = (fraud_count / total_count) if total_count > 0 else 0
            st.metric("Detected Fraud (Last 20)", fraud_count)
            st.metric("Total Sampled", total_count)
            st.metric("Fraud Rate", f"{fraud_rate:.2%}")
            if fraud_count > 0:
                st.warning(f"🚨 ALERT: {fraud_count} suspicious transactions found in recent window.")
    time.sleep(2)
