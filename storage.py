import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

SHEET_ID = "1JeDkFb7sdMfsDqccFHf0_-GZLxBI9n27aMSxl3sl0rA"

creds = Credentials.from_service_account_file("credentials.json", scopes=SCOPES)
client = gspread.authorize(creds)

def save_to_google_doc(conversation):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    sheet = client.open_by_key(SHEET_ID).sheet1
    
    for message in conversation:
        if message["role"] != "system":
            sheet.append_row([now, message["role"], message["content"]])
    
    print("✅ Saved to Google Sheets successfully!")