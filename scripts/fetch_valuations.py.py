import pandas as pd
import requests
import json
from datetime import datetime
from io import StringIO
from dotenv import load_dotenv

load_dotenv()

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

url = "https://en.wikipedia.org/wiki/Forbes_list_of_the_most_valuable_football_clubs"

response = requests.get(url, headers=headers)
tables = pd.read_html(StringIO(response.text))

df = tables[0]

# Clean column names
df.columns = ["rank_2025", "rank_2024", "club", "country", "value_billions", "pct_change", "revenue_millions"]

# Clean data
df["rank_2025"]        = pd.to_numeric(df["rank_2025"], errors="coerce")
df["rank_2024"]        = pd.to_numeric(df["rank_2024"], errors="coerce")
df["value_billions"]   = pd.to_numeric(df["value_billions"], errors="coerce")
df["pct_change"]       = pd.to_numeric(df["pct_change"], errors="coerce")
df["revenue_millions"] = pd.to_numeric(df["revenue_millions"], errors="coerce")
df["fetched_at"]       = datetime.now().strftime("%Y-%m-%d")

# Drop any empty rows
df = df.dropna(subset=["club"])

# Print clean table
print(f"\n{'Rank':<6} {'Club':<25} {'Country':<12} {'Value ($B)':<12} {'% Change':<10} {'Revenue ($M)'}")
print("-" * 80)
for _, row in df.iterrows():
    print(f"{int(row['rank_2025']):<6} {row['club']:<25} {row['country']:<12} ${row['value_billions']:<11} {row['pct_change']:<10} ${row['revenue_millions']}")

# Save as JSON for n8n
results = df.to_dict(orient="records")
print(f"\nTotal clubs: {len(results)}")
print(json.dumps(results[:3], indent=2))