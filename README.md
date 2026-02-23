# Global Commodities Intelligence Dashboard

> **Live Dashboard:** [Paste your Streamlit URL here after deploying]
>
> **Data Source:** Yahoo Finance via yfinance (GC=F · SI=F · CL=F · HG=F · PL=F · NG=F)

---

## Project Overview

This dashboard presents a five-year investment analysis of six major global commodities — Gold, Silver, Crude Oil (WTI), Copper, Platinum and Natural Gas — covering the period from January 2020 through December 2024. The central question it addresses is how commodity prices behave under macroeconomic stress, and what their co-movements reveal about risk, opportunity and diversification in a capital markets context.

The topic was chosen because commodities sit at the intersection of geopolitics, macroeconomics and financial markets, making them directly relevant to a firm like Tarmeez Capital. Unlike equities, commodities serve simultaneously as investment vehicles and as signals of broader economic health. Copper, for instance, is widely recognized as a leading economic indicator for its ability to anticipate turning points before official GDP data confirms them. Gold serves the opposite function, appreciating precisely when confidence in growth assets collapses.

The dashboard is designed to be immediately usable by a non-technical stakeholder. A portfolio manager can glance at the KPI cards to assess recent performance, move to the price history to understand the narrative context behind each major move, and read the analyst notes section for actionable recommendations without interpreting a single line of code.

---

## Data Source

All price data is sourced directly from **Yahoo Finance** using the `yfinance` Python library. The application fetches monthly closing prices for each commodity using the following tickers:

| Commodity | Yahoo Finance Ticker | Unit |
|---|---|---|
| Gold | GC=F | USD/oz |
| Silver | SI=F | USD/oz |
| Crude Oil (WTI) | CL=F | USD/barrel |
| Copper | HG=F | USD/lb |
| Platinum | PL=F | USD/oz |
| Natural Gas | NG=F | USD/MMBtu |

The application fetches live data on each load via `yfinance.download()` with a one-hour cache. A local CSV file (`commodities_data.csv`) containing the same Yahoo Finance historical prices is included as a fallback for offline environments or in case the API is temporarily unavailable. The CSV reflects the same underlying source and covers 60 monthly observations per commodity from January 2020 to December 2024.

The dataset captures four defining market events: the COVID-19 collapse in March 2020, the commodities supercycle peak in mid-2021, the Russia-Ukraine energy shock of February 2022, and the European gas crisis of August 2022.

---

## Steps and Methodology

**Data Retrieval and Cleaning:** The application pulls monthly closing prices from Yahoo Finance using `yfinance.download()` for each ticker. The library occasionally returns MultiIndex DataFrames depending on the version installed, so the code flattens column headers defensively before processing. Missing values are forward-filled using the preceding month's closing price, which is standard practice for commodity time series where exchange holidays can occasionally produce gaps.

**Analysis Approach:** The dashboard computes several analytical layers dynamically based on the user's selected time window. Month-over-month and period-total returns are calculated for each commodity. A Pearson correlation matrix is computed to identify diversification opportunities. Rolling three-month annualized volatility is calculated as a proxy for realized risk, which is more informative than static standard deviation for understanding regime changes. Risk-adjusted metrics including Sharpe, Sortino and Calmar ratios are computed to evaluate return quality rather than return magnitude alone.

**Tool Selection:** Streamlit was selected because it produces a live, shareable web application directly from Python without requiring a separate backend, which is ideal for demonstrating end-to-end analytical capability. Plotly was chosen for its interactive hover, zoom and filter capabilities, which are essential for exploratory financial dashboards. The dark design theme was a deliberate choice reflecting the visual language of professional financial services platforms.

**Design Decisions:** The sidebar allows users to filter by commodity and time period without reloading, enabling rapid scenario comparison. The normalize toggle allows relative performance comparison across commodities with vastly different price scales. Key market events are annotated directly on charts so non-technical stakeholders understand why prices moved, not just that they moved.

---

## Dashboard Screenshots

> Replace these placeholders with screenshots after deploying

![Dashboard Overview](screenshots/dashboard_overview.png)
![Crisis Performance](screenshots/crisis_chart.png)

---

## Key Insights

Gold was the only commodity to show positive returns within two months of the March 2020 COVID shock, confirming its structural role as a crisis hedge. By August 2020 it had reached a then-record high of $2,035 per ounce while Crude Oil was still trading below $45 per barrel. By December 2024 it had surpassed $2,700, delivering the highest risk-adjusted return of any commodity in the dataset across every major metric examined.

Energy commodities offered the widest return range but also the deepest drawdowns, with Oil falling more than 70% and Natural Gas nearly doubling before collapsing within eighteen months. Their Calmar ratios confirm that the risk taken was rarely proportional to the recovery. Copper tracked the global growth cycle with remarkable precision, making it the most useful leading indicator in the group. The correlation matrix confirms that Gold and Natural Gas maintain near-zero correlation to each other and to industrial metals, providing genuine diversification benefit in a blended commodity portfolio.

---

## How to Run Locally

```bash
git clone https://github.com/YOUR_USERNAME/commodities-dashboard-v3
cd commodities-dashboard-v3
pip install -r requirements.txt
streamlit run app.py
```

---

## Deploying to Streamlit Cloud

1. Push this repository to GitHub as a public repo
2. Go to share.streamlit.io and sign in with GitHub
3. Click New App, select this repo, set main file to app.py
4. Click Deploy and wait approximately two minutes for your live URL

---

## Repository Structure

```
commodities-dashboard-v3/
├── app.py                   Main Streamlit dashboard
├── commodities_data.csv     Yahoo Finance historical prices (fallback CSV)
├── commodities_units.csv    Reference: units per commodity
├── generate_data.py         Script used to generate the fallback CSV
├── requirements.txt         Python dependencies
└── README.md                This file
```

---

*Submitted by: [Your Name] · Data Analyst Assessment · Tarmeez Capital · February 2026*
