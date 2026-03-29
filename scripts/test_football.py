import requests
from datetime import datetime
from dotenv import load_dotenv
import os
load_dotenv()
API_KEY = os.getenv("RAPIDAPI_KEY")

url = "https://free-api-live-football-data.p.rapidapi.com/football-get-all-transfers"

headers = {
    "X-RapidAPI-Key": API_KEY,
    "X-RapidAPI-Host": "free-api-live-football-data.p.rapidapi.com"
}

params = {"page": "1"}

response = requests.get(url, headers=headers, params=params)
data = response.json()

transfers = data["response"]["transfers"]

print(f"{'#':<4} {'Player':<25} {'Position':<6} {'From Club':<25} {'To Club':<25} {'Type':<15} {'Market Value':<15} {'Date'}")
print("-" * 130)

for i, t in enumerate(transfers, 1):
    name          = t.get("name", "Unknown")
    position      = (t.get("position") or {}).get("label", "?")   # ← fix here
    from_club     = t.get("fromClub", "?")
    to_club       = t.get("toClub", "?")
    transfer_type = t.get("transferType", {}).get("text", "?")

    mv = t.get("marketValue")
    market_value  = f"€{mv:,}" if mv else "N/A"

    raw_date = t.get("transferDate", "")
    try:
        date = datetime.strptime(raw_date, "%Y-%m-%dT%H:%M:%SZ").strftime("%d %b %Y")
    except:
        date = "?"

    print(f"{i:<4} {name:<25} {position:<6} {from_club:<25} {to_club:<25} {transfer_type:<15} {market_value:<15} {date}")