# ⚽📊 Football Transfer Market Intelligence Pipeline

![Dashboard](dashboard.png)

> An automated end-to-end data pipeline that collects, processes, and visualizes football transfer market data combined with club financial valuations — built with n8n, Python, and Power BI.

---

## 📌 Project Overview

This project automates the collection of daily football transfer activity and weekly club financial valuations, processes them using Python for sentiment analysis and statistical insights, and presents the results in an interactive Power BI dashboard.

The pipeline runs automatically via n8n Cloud workflows — no manual data collection required.

---

## 🏗️ Architecture

```
RapidAPI (Transfers)          Wikipedia (Forbes Valuations)
        │                               │
        ▼                               ▼
  n8n Workflow 1               n8n Workflow 2
  (Daily trigger)              (Weekly trigger)
        │                               │
        ▼                               ▼
         Google Sheets (Cloud Warehouse)
                      │
                      ▼
            Python Analytics Layer
         (pandas, TextBlob, gspread)
                      │
                      ▼
              Power BI Dashboard
```

| Layer | Tool | Purpose |
|---|---|---|
| Automation | n8n Cloud | Scheduled data collection workflows |
| Football Data | Free API Live Football Data (RapidAPI) | Daily transfer activity |
| Financial Data | Wikipedia — Forbes Football Club Valuations | Club valuations & revenue |
| Processing | Python (pandas, TextBlob, gspread) | Cleaning, sentiment analysis, EDA |
| Storage | Google Sheets | Cloud data warehouse |
| Visualization | Power BI | Interactive dashboard with DAX measures |

---

## 📊 Dashboard

The Power BI dashboard contains:

**KPI Cards**
- Total transfers tracked
- Average market value per transfer
- Maximum single transfer value
- Total loan transfers

**Visuals**
- 📊 Avg Market Value by Position — horizontal bar chart
- 🍩 Transfer Type Split — donut chart (loan vs permanent)
- 📋 Top 10 Most Valuable Transfers — conditional formatted table
- 📊 Club Valuations ($B) — horizontal bar chart ranked by value
- 🥧 Transfer Sentiment Analysis — pie chart with NLP scoring

---

## 🔍 Key Insights

- **100 transfers** tracked with market values ranging up to **€10.3M**
- **LW is the most valuable position** — averaging **€3.6M** per transfer
- **53% loan deals** vs 47% permanent transfers — loan market dominates
- **Real Madrid** leads club valuations at **$6.75B**, followed by Manchester United at $6.60B
- **95% neutral sentiment** in transfer activity — 5% positive
- Top transfer: **Kerim Alajbegovic** (Salzburg → Leverkusen) at €10.3M

---

## 🔄 n8n Workflows

### Workflow 1 — Daily Transfer Pipeline
```
Schedule Trigger (9:00 AM daily)
    → HTTP Request (RapidAPI Football Transfers)
    → Code Node (clean & format data)
    → Google Sheets (append to transfers tab)
```

### Workflow 2 — Weekly Valuation Pipeline
```
Schedule Trigger (Monday 9:30 AM)
    → HTTP Request (Wikipedia Forbes page)
    → Code Node (parse HTML table)
    → Google Sheets (update stock_prices tab)
```

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![pandas](https://img.shields.io/badge/pandas-2.0-lightblue?logo=pandas)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)
![n8n](https://img.shields.io/badge/n8n-Cloud-orange)
![Google Sheets](https://img.shields.io/badge/Google%20Sheets-API-green?logo=googlesheets)

`Python` • `pandas` • `TextBlob` • `gspread` • `n8n Cloud` • `Google Sheets API` • `Power BI` • `DAX` • `RapidAPI` • `Wikipedia Scraping`

---

## 📁 Project Structure

```
football-finance-pipeline/
├── scripts/
│   ├── fetch_sheets.py         # Pull data from Google Sheets into Python
│   ├── fetch_stocks.py         # Club valuation scraper (Wikipedia)
│   ├── test_football.py        # Football API connection test
│   ├── test_finance.py         # Finance data connection test
│   ├── analyze.py              # EDA, sentiment & correlation analysis
│   └── setup_db.py             # Database initialization
├── data/
│   ├── transfers_clean.csv     # Cleaned transfer records
│   ├── valuations_clean.csv    # Club valuations & revenue
│   ├── sentiment.csv           # Sentiment analysis summary
│   ├── transfer_types.csv      # Loan vs permanent breakdown
│   ├── position_value.csv      # Avg value by player position
│   └── top_transfers.csv       # Top 10 most valuable transfers
├── dashboard.png               # Power BI dashboard screenshot
├── .env.example                # Environment variables template
├── .gitignore                  # Excludes .env, credentials, venv
├── requirements.txt            # Python dependencies
└── README.md
```

---

## 🚀 How to Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/football-finance-pipeline.git
cd football-finance-pipeline
```

### 2. Set up virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
```bash
cp .env.example .env
```
Fill in your keys in `.env`:
```
RAPIDAPI_KEY=your_rapidapi_key
FINNHUB_KEY=your_finnhub_key
```

### 5. Add Google credentials
- Download your `credentials.json` from Google Cloud Console
- Place it in the project root
- Share your Google Sheet with the service account email

### 6. Run the analysis
```bash
python scripts/analyze.py
```

CSV files will be exported to the `/data` folder, ready to import into Power BI.

---

## 📋 Requirements

```
pandas
gspread
oauth2client
textblob
requests
yfinance
python-dotenv
lxml
```

---

## 🔐 Environment Variables

Create a `.env` file in the project root:

| Variable | Description |
|---|---|
| `RAPIDAPI_KEY` | Your RapidAPI key for football transfer data |
| `FINNHUB_KEY` | Your Finnhub API key (optional) |

Never commit `.env` or `credentials.json` to GitHub.

---

## 👤 Author

**Ahmed Hamdi Hegazi**
- 📧 ahmed.hegazi03@outlook.com
- 💼 [LinkedIn](https://www.linkedin.com/in/ahmed-hamdi-hegazi/)
- 🐙 [GitHub](https://github.com/AHAH000)
- 🌐 [Portfolio](https://lace-moat-64c.notion.site/Ahmed-Hamdi-Data-Analyst-2b0e6b537827809cb93eeaaba801acf2?pvs=74)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).