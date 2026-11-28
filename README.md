# 📊 US Stock & ETF Comparison

* **Live Demo**: [US Stock Comparison Dashboard](https://us-etf-comparison-fwxajappnqdk2ek94i3kk7q.streamlit.app/)
* **Introducation**: [US Stock Comparison Dashboard](https://buymeacoffee.com/qingning618/us-stock-etf-comparison-analysis)

---

### 🌟 Introduction
This is a professional-grade **US Stock & ETF Analysis and Portfolio Management Dashboard** built with **Python** and **Streamlit**.

---

### ✨ Core Features
- ⚔️ **Multi-Asset Performance & Risk Comparison (`Comparison`)**
  - Compare cumulative returns across multiple stocks/ETFs over custom time horizons.
  - Detailed risk-adjusted performance ledger: automatically calculates **CAGR, Sharpe Ratio, Max Drawdown**, and more.

---

### 📂 Directory Structure
```text
.
├── app.py                      # 🏠 Root router & global sidebar (includes donation links)
├── pages/                      # 📁 Streamlit multi-page directory
│   └── 1_comparison.py       # Multi-asset performance comparison & risk analytics
├── strategy.py                 # Core quantitative algorithms & risk management logic
├── ui.py                       # UI rendering components (CSS styles, KPI cards, banners)
├── data.py                     # Data fetcher, caching & robust 3-tier dividend yield engine (yfinance)
├── requirements.txt            # Python dependency list
└── README.md                   # Project documentation
```

---

### 🍋‍🟩 Support My Work

If you find my projects or tools helpful, feel free to buy me a coffee! Your support helps keep my open-source tools running and motivates me to build more.

[![Buy me a lime](https://img.buymeacoffee.com/button-api/?text=Buy%20me%20a%20lime&emoji=🍋‍🟩&slug=qingning618&button_colour=40DCA5&font_colour=ffffff&font_family=Cookie&outline_colour=000000&coffee_colour=FFDD00)](https://buymeacoffee.com/qingning618)