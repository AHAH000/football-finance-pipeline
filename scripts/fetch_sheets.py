import gspread
import pandas as pd
from oauth2client.service_account import ServiceAccountCredentials

# Connect to Google Sheets
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds  = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)

# Open the spreadsheet
sheet = client.open("Football Finance Pipeline")

# Read transfers tab
transfers_ws = sheet.worksheet("transfers")
transfers_df = pd.DataFrame(transfers_ws.get_all_records())

# Read valuations tab
valuations_ws = sheet.worksheet("stock_prices")
valuations_df = pd.DataFrame(valuations_ws.get_all_records())

print("=== Transfers ===")
print(f"Rows: {len(transfers_df)}")
print(transfers_df.head(3))

print("\n=== Valuations ===")
print(f"Rows: {len(valuations_df)}")
print(valuations_df.head(3))
