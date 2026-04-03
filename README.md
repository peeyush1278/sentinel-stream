# 🛡️ SentinelStream: Real-Time Fraud Detection Engine

SentinelStream is a high-performance Machine Learning system designed to identify fraudulent transactions in real-time using a streaming architecture. Built with **Zero Cloud Cost** using serverless infrastructure, it demonstrates the key skills required for a modern ML Engineer: Low-latency inference, feature engineering at scale, and real-time monitoring.

![SentinelStream Architecture](./architecture_diagram.png)

## 🚀 Key Features

*   **Streaming Backbone:** Uses **Redis Streams** for horizontally scalable event ingestion and processing.
*   **Production Inference:** Deploys an **XGBoost model** trained specifically for extreme class imbalances (Fraud vs. Legit).
*   **Dynamic Feature Engineering:** Computes stateful features (e.g., historical transaction patterns) on-the-fly using Redis as a high-speed Feature Store.
*   **Live Monitoring Dashboard:** Real-time visualization built with **Streamlit**, showing a live feed of flagged transactions and fraud alerts.

## 🛠️ Technology Stack

*   **ML Core:** Python, XGBoost, Scikit-learn, Pandas.
*   **Infastructure:** Upstash (Serverless Redis & Streams).
*   **DevOps:** GitHub Actions, Docker.
*   **Frontend:** Streamlit, Plotly.

## 🏁 Quick Start

1.  **Clone & Install:**
    ```bash
    pip install -r requirements.txt
    ```
2.  **Setup Credentials:**
    - Create a `.env` file from the provided `.env.example` and add your Redis credentials.
3.  **Run Pipeline:**
    - `python src/streaming/producer.py` (Simulate stream)
    - `python src/streaming/processor.py` (Real-time inference)
    - `streamlit run dashboard/app.py` (Dashboard)

---
*Created as part of a high-impact Machine Learning Portfolio.*
