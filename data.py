import streamlit as st
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta


@st.cache_data(ttl=3600)
def load_all_historical_returns(tickers):
    """Fetch pure close price history for a given group of tickers (for comparison page)"""
    df_combined = pd.DataFrame()
    for t in tickers:
        try:
            ticker_obj = yf.Ticker(t)
            hist = ticker_obj.history(period="max")
            
            if not hist.empty and 'Close' in hist.columns:
                hist.index = hist.index.tz_localize(None) # type: ignore
                df_combined[t] = hist['Close']
        except Exception as e:
            print(f"Failed to fetch historical data for {t}: {e}")
            pass
            
    return df_combined.dropna()


@st.cache_data(ttl=3600)
def fetch_ticker_fundamentals(tickers):
    """
    Fetch Latest Price, Avg Daily Trading Volume (3M), and Expense Ratio (or N/A for individual stocks) using yfinance.
    Returns DataFrame with Rows = Tickers, Columns = Metrics.
    """
    info_list = []
    for ticker in tickers:
        try:
            yt = yf.Ticker(ticker)
            info = yt.info
            
            price = info.get("currentPrice") or info.get("regularMarketPrice") or info.get("navPrice")
            avg_vol = info.get("averageVolume") or info.get("averageDailyVolume3Month") or info.get("volume")
            exp_ratio = info.get("expenseRatio") or info.get("netExpenseRatio")
            
            if exp_ratio is not None:
                exp_ratio_str = f"{exp_ratio * 100:.2f}%" if exp_ratio < 0.01 else f"{exp_ratio:.2f}%"
            else:
                exp_ratio_str = "N/A (Stock)"
                
            info_list.append({
                "Ticker": ticker,
                "Latest Price": f"${price:,.2f}" if price else "N/A",
                "Avg Vol (3M)": f"{avg_vol:,.0f}" if avg_vol else "N/A",
                "Expense Ratio": exp_ratio_str
            })
        except Exception:
            info_list.append({
                "Ticker": ticker,
                "Latest Price": "N/A",
                "Avg Vol (3M)": "N/A",
                "Expense Ratio": "N/A"
            })
    df = pd.DataFrame(info_list).set_index("Ticker")
    return df


def filter_by_range(df, range_str):
    if df is None or df.empty:
        return df
    
    now = datetime.now()
    if range_str == "1Y":
        start = now - timedelta(days=365)
    elif range_str == "3Y":
        start = now - timedelta(days=365*3)
    elif range_str == "5Y":
        start = now - timedelta(days=365*5)
    elif range_str == "10Y":
        start = now - timedelta(days=365*10)
    else:  # "Max"
        return df
        
    return df[df.index >= start]


def get_range_years_limit(range_str):
    mapping = {"1Y": 1, "3Y": 3, "5Y": 5, "10Y": 10, "Max": 30}
    return mapping.get(range_str, 10)