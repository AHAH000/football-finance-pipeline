import gspread
import pandas as pd
from oauth2client.service_account import ServiceAccountCredentials
from textblob import TextBlob
from datetime import datetime
import os

# ── 1. Connect & fetch ──────────────────────────────────────────────
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]
creds  = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)
sheet  = client.open("Football Finance Pipeline")

transfers_df  = pd.DataFrame(sheet.worksheet("transfers").get_all_records())
valuations_df = pd.DataFrame(sheet.worksheet("stock_prices").get_all_records())

# ── 2. Clean transfers ───────────────────────────────────────────────
transfers_df["market_value"]  = pd.to_numeric(transfers_df["market_value"], errors="coerce").fillna(0)
transfers_df["transfer_date"] = pd.to_datetime(transfers_df["transfer_date"], errors="coerce")
transfers_df["on_loan"]       = transfers_df["on_loan"].astype(str).str.upper() == "TRUE"
transfers_df                  = transfers_df.dropna(subset=["name", "transfer_date"])

# ── 3. Clean valuations ──────────────────────────────────────────────
valuations_df["value_billions"]   = pd.to_numeric(valuations_df["value_billions"],   errors="coerce")
valuations_df["revenue_millions"] = pd.to_numeric(valuations_df["revenue_millions"], errors="coerce")
valuations_df["pct_change"]       = pd.to_numeric(valuations_df["pct_change"],       errors="coerce")

# Fix Real Madrid revenue
valuations_df.loc[valuations_df["club"] == "Real Madrid", "revenue_millions"] = 1129

# ── 4. Sentiment analysis ────────────────────────────────────────────
def get_sentiment(row):
    text  = f"{row['name']} transferred from {row['from_club']} to {row['to_club']} {row['transfer_type']}"
    blob  = TextBlob(text)
    score = blob.sentiment.polarity
    if score > 0.1:
        label = "positive"
    elif score < -0.1:
        label = "negative"
    else:
        label = "neutral"
    return pd.Series({"sentiment_score": round(score, 4), "sentiment_label": label})

transfers_df[["sentiment_score", "sentiment_label"]] = transfers_df.apply(get_sentiment, axis=1)

# ── 5. Transfer summary stats ────────────────────────────────────────
print("\n=== Transfer Summary ===")
print(f"Total transfers:     {len(transfers_df)}")
print(f"On loan:             {transfers_df['on_loan'].sum()}")
print(f"Permanent:           {(~transfers_df['on_loan']).sum()}")
print(f"Avg market value:    €{transfers_df['market_value'].mean():,.0f}")
print(f"Max market value:    €{transfers_df['market_value'].max():,.0f}")

# ── 6. Transfers by type ─────────────────────────────────────────────
transfer_type_counts = transfers_df.groupby("transfer_type").agg(
    count=("name", "count"),
    avg_market_value=("market_value", "mean")
).reset_index()

print("\n=== Transfers by Type ===")
print(transfer_type_counts)

# ── 7. Average market value by position ──────────────────────────────
position_value = transfers_df.groupby("position").agg(
    count=("name", "count"),
    avg_market_value=("market_value", "mean")
).reset_index().sort_values("avg_market_value", ascending=False)

print("\n=== Average Market Value by Position ===")
print(position_value)

# ── 8. Top 10 most valuable transfers ────────────────────────────────
top_transfers = transfers_df.nlargest(10, "market_value")[
    ["name", "position", "from_club", "to_club", "market_value", "transfer_type"]
]
print("\n=== Top 10 Most Valuable Transfers ===")
print(top_transfers.to_string(index=False))

# ── 9. Sentiment breakdown ───────────────────────────────────────────
print("\n=== Sentiment Breakdown ===")
print(transfers_df["sentiment_label"].value_counts())

sentiment_summary = transfers_df.groupby("sentiment_label").agg(
    count=("sentiment_score", "count"),
    avg_score=("sentiment_score", "mean"),
    avg_market_value=("market_value", "mean")
).reset_index()

# ── 10. Top 5 most valuable clubs ────────────────────────────────────
print("\n=== Top 5 Most Valuable Clubs ===")
print(valuations_df[["club", "country", "value_billions", "revenue_millions"]].head())

# ── 11. Export all CSVs for Power BI ─────────────────────────────────
os.makedirs("data", exist_ok=True)

transfers_df.to_csv("data/transfers_clean.csv",        index=False)
valuations_df.to_csv("data/valuations_clean.csv",      index=False)
sentiment_summary.to_csv("data/sentiment.csv",         index=False)
transfer_type_counts.to_csv("data/transfer_types.csv", index=False)
position_value.to_csv("data/position_value.csv",       index=False)
top_transfers.to_csv("data/top_transfers.csv",         index=False)
valuations_df.to_csv("data/correlation.csv",           index=False)

print("\n✓ All CSVs exported to /data folder")
print("  - transfers_clean.csv")
print("  - valuations_clean.csv")
print("  - sentiment.csv")
print("  - transfer_types.csv")
print("  - position_value.csv")
print("  - top_transfers.csv")
print("  - correlation.csv")