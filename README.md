# ⚽📊 Football Transfer Market Intelligence Pipeline

An automated end-to-end data pipeline that collects, processes, and visualizes football transfer market data combined with club financial valuations.

## 🏗️ Architecture

| Layer | Tool | Purpose |
|---|---|---|
| Automation | n8n Cloud | Scheduled data collection workflows |
| Football Data | Free API Live Football Data | Daily transfer activity |
| Financial Data | Wikipedia (Forbes) | Club valuations & revenue |
| Processing | Python (pandas, TextBlob) | Cleaning, sentiment analysis |
| Storage | Google Sheets | Cloud data warehouse |
| Visualization | Power BI | Interactive dashboard |

## 📊 Dashboard Insights

- **100 transfers** tracked with market values up to €10.3M
- **LW is the most valuable position** — avg €3.6M per transfer
- **53% loan deals** vs 47% permanent transfers
- **Real Madrid** leads club valuations at $6.75B
- Sentiment analysis on transfer activity using NLP

## 🔄 n8n Workflows

- **Workflow 1** — Daily transfer data collection → Google Sheets
- **Workflow 2** — Weekly club valuation scraping → Google Sheets

## 🛠️ Tech Stack

`Python` `pandas` `TextBlob` `n8n` `Google Sheets API` `Power BI` `DAX` `RapidAPI` `gspread`

## 📁 Project Structure
```
football-finance-pipeline/
├── scripts/
│   ├── fetch_sheets.py       # Pull data from Google Sheets
│   ├── fetch_stocks.py       # Club valuation scraper
│   ├── analyze.py            # EDA, sentiment & correlation
│   └── setup_db.py           # Database initialization
├── data/
│   ├── transfers_clean.csv
│   ├── valuations_clean.csv
│   ├── sentiment.csv
│   ├── transfer_types.csv
│   ├── position_value.csv
│   └── top_transfers.csv
├── .env.example
├── requirements.txt
└── README.md
```

## 🚀 How to Run

1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Add your API keys to `.env`
4. Run `python scripts/analyze.py`

## 📈 Key Findings

- Wingers (LW/RW) command the highest transfer fees
- Loan market slightly dominates over permanent deals
- Top transfer: Kerim Alajbegovic (Salzburg → Leverkusen) at €10.3M