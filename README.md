# 📈 FinTech Stock Data Analyzer

## 🚀 Project Overview
An advanced, full-stack Python application designed to ingest historical stock market data, compute critical technical indicators (SMA, Volatility, Daily Returns), and visualize actionable financial insights through a premium Streamlit dashboard. 

## 🧠 Problem Statement & Industry Relevance
Raw financial data is difficult to interpret. Quantitative analysts and FinTech companies require automated pipelines to clean data, compute rolling statistics, and visualize trends for algorithmic trading and risk assessment. This project simulates that industry workflow.

## ✨ Features
*   **Automated Data Ingestion:** Fetches real-time and historical data via `yfinance`.
*   **Technical Indicators:** Computes 20-day/50-day Simple Moving Averages.
*   **Risk Metrics:** Calculates annualized volatility and daily returns.
*   **Decoupled Architecture:** Includes a FastAPI backend option for scalability.
*   **Interactive UI:** Premium Plotly visualizations hosted on Streamlit.

## 🛠️ Tech Stack
*   **Language:** Python 3.10+
*   **Data Processing:** Pandas, NumPy
*   **Backend:** FastAPI, Uvicorn
*   **Frontend:** Streamlit, Plotly
*   **Data Source:** yfinance API

## 💻 How to Run Locally
1. Clone the repository: `git clone https://github.com/yourusername/FinTech-Stock-Data-Analyzer.git`
2. Create virtual environment: `python -m venv venv`
3. Activate and install dependencies: `pip install -r requirements.txt`
4. Run the dashboard: `streamlit run src/app.py`

## ⚠️ Disclaimer
**This project is strictly for educational purposes.** The data and analysis provided by this application do not constitute financial advice. Always do your own research before making investment decisions.