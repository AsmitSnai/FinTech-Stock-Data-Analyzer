from fastapi import FastAPI, HTTPException
from src.analyzer import StockAnalyzer

app = FastAPI(title="Stock Market API")

@app.get("/analyze/{ticker}")
def analyze_stock(ticker: str, start: str, end: str):
    analyzer = StockAnalyzer(ticker, start, end)
    if not analyzer.fetch_data():
        raise HTTPException(status_code=404, detail="Data not found")
    
    df = analyzer.compute_indicators()
    stats = analyzer.get_summary_stats(df)
    
    # Convert dates to strings for JSON serialization
    df['Date'] = df['Date'].astype(str)
    
    return {
        "ticker": ticker.upper(),
        "summary": stats,
        "data": df.to_dict(orient="records")
    }

# Run via: uvicorn src.api:app --reload