import yfinance as yf
import pandas as pd
import numpy as np

class StockAnalyzer:
    def __init__(self, ticker: str, start_date: str, end_date: str):
        self.ticker = ticker
        self.start_date = start_date
        self.end_date = end_date
        self.data = None

    def fetch_data(self):
        """Fetches stock data from Yahoo Finance."""
        try:
            self.data = yf.download(self.ticker, start=self.start_date, end=self.end_date)
            if self.data.empty:
                raise ValueError("No data found for the given ticker and dates.")
            # Flatten multi-index columns if they exist (yfinance quirk)
            if isinstance(self.data.columns, pd.MultiIndex):
                self.data.columns = self.data.columns.droplevel(1)
            self.data.reset_index(inplace=True)
            return True
        except Exception as e:
            print(f"Error fetching data: {e}")
            return False

    def compute_indicators(self):
        """Calculates Returns, Volatility, and Moving Averages."""
        if self.data is None or self.data.empty:
            return None
        
        df = self.data.copy()
        
        # Daily Returns
        df['Daily_Return'] = df['Close'].pct_change()
        
        # Volatility (Rolling 20-day standard deviation)
        df['Volatility'] = df['Daily_Return'].rolling(window=20).std() * np.sqrt(252) # Annualized
        
        # Moving Averages
        df['SMA_20'] = df['Close'].rolling(window=20).mean()
        df['SMA_50'] = df['Close'].rolling(window=50).mean()
        
        return df

    def get_summary_stats(self, df):
        """Returns a dictionary of key metrics."""
        return {
            "Start Price": round(df['Close'].iloc[0], 2),
            "End Price": round(df['Close'].iloc[-1], 2),
            "Highest Price": round(df['High'].max(), 2),
            "Lowest Price": round(df['Low'].min(), 2),
            "Average Daily Volume": int(df['Volume'].mean())
        }