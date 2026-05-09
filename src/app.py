import sys
import os

# ---------------------------------------------------------
# PATH RESOLUTION FIX
# Automatically adds the project root to the Python path 
# to prevent "ModuleNotFoundError: No module named 'src'"
# ---------------------------------------------------------
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import plotly.graph_objects as go
from datetime import date, timedelta
from src.analyzer import StockAnalyzer

# UI Configuration
st.set_page_config(page_title="FinTech Stock Analyzer", layout="wide", page_icon="📈")

# Title and Description
st.title("📈 Advanced Stock Market Data Analyzer")
st.markdown("Analyze historical trends, compute moving averages, and evaluate volatility.")

# Sidebar Controls
st.sidebar.header("Data Parameters")
ticker = st.sidebar.text_input("Stock Ticker Symbol (e.g., AAPL, TSLA, NVDA)", "NVDA")
start_date = st.sidebar.date_input("Start Date", date.today() - timedelta(days=365))
end_date = st.sidebar.date_input("End Date", date.today())

if st.sidebar.button("Analyze Data"):
    with st.spinner(f"Fetching data for {ticker}..."):
        # Initialize Analyzer
        analyzer = StockAnalyzer(ticker, str(start_date), str(end_date))
        success = analyzer.fetch_data()
        
        if success:
            df = analyzer.compute_indicators()
            stats = analyzer.get_summary_stats(df)
            
            # Top Level Metrics
            st.subheader(f"Key Metrics: {ticker.upper()}")
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Start Price", f"${stats['Start Price']}")
            col2.metric("End Price", f"${stats['End Price']}")
            col3.metric("Highest Price", f"${stats['Highest Price']}")
            col4.metric("Avg Volume", f"{stats['Average Daily Volume']:,}")
            
            # Interactive Chart: Price & Moving Averages
            st.subheader("Price Trend & Moving Averages")
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=df['Date'], y=df['Close'], name='Close Price', line=dict(color='#1f77b4'))) # Premium Blue
            fig.add_trace(go.Scatter(x=df['Date'], y=df['SMA_20'], name='20-Day SMA', line=dict(color='#ff7f0e', dash='dot'))) # Orange dashed
            fig.add_trace(go.Scatter(x=df['Date'], y=df['SMA_50'], name='50-Day SMA', line=dict(color='#d62728', dash='dash'))) # Red dashed
            fig.update_layout(
                xaxis_title="Date", 
                yaxis_title="Price (USD)", 
                hovermode="x unified", 
                template="plotly_white",
                margin=dict(l=0, r=0, t=30, b=0)
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Interactive Chart: Risk & Volatility
            st.subheader("Risk Analysis: Annualized Volatility")
            fig_vol = go.Figure()
            fig_vol.add_trace(go.Scatter(
                x=df['Date'], 
                y=df['Volatility'], 
                name='Volatility', 
                fill='tozeroy', 
                line=dict(color='#9467bd') # Premium Purple
            ))
            fig_vol.update_layout(
                xaxis_title="Date", 
                yaxis_title="Volatility", 
                template="plotly_white",
                margin=dict(l=0, r=0, t=30, b=0)
            )
            st.plotly_chart(fig_vol, use_container_width=True)

            # Raw Data Expander & Download
            with st.expander("View Raw Data (Dataframe)"):
                st.dataframe(df, use_container_width=True)
                csv = df.to_csv(index=False)
                st.download_button(
                    label="Download Data as CSV", 
                    data=csv, 
                    file_name=f"{ticker}_analysis.csv", 
                    mime="text/csv"
                )
                
        else:
            st.error("Failed to fetch data. Please check the ticker symbol and date range.")