import numpy as np
import pandas as pd
from datetime import datetime, timedelta


def calculate_performance_metrics(df_prices):
    metrics = []
    trading_days = 252
    
    for ticker in df_prices.columns:
        series = df_prices[ticker].dropna()
        if len(series) < 2:
            continue
            
        # 1. Total Cumulative Return
        total_return = (series.iloc[-1] / series.iloc[0]) - 1
        
        # 2. Compound Annual Growth Rate (CAGR)
        days = (series.index[-1] - series.index[0]).days
        years = days / 365.25
        cagr = (series.iloc[-1] / series.iloc[0]) ** (1 / years) - 1 if years > 0 else 0
        
        # 3. Annualized Volatility
        daily_returns = series.pct_change().dropna()
        annual_volatility = daily_returns.std() * np.sqrt(trading_days)
        
        # 4. Max Drawdown
        rolling_max = series.cummax()
        drawdown = (series - rolling_max) / rolling_max
        max_drawdown = drawdown.min()
        
        # 5. Sharpe Ratio (assuming risk-free rate of 4.0% / 0.04)
        risk_free_rate = 0.04
        sharpe_ratio = (cagr - risk_free_rate) / annual_volatility if annual_volatility > 0 else 0
        
        metrics.append({
            "Ticker": ticker,
            "Cumulative Return": total_return * 100,
            "CAGR (Annual Return)": cagr * 100,
            "Annualized Volatility": annual_volatility * 100,
            "Max Drawdown": max_drawdown * 100,
            "Sharpe Ratio": sharpe_ratio
        })
        
    df_result = pd.DataFrame(metrics)
    if not df_result.empty:
        df_result.set_index("Ticker", inplace=True)
    return df_result