
import os
from dotenv import load_dotenv
# This line is critical—it loads the .env file into your environment
load_dotenv()
import os.path
import time
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from openai import OpenAI

# 1. SETUP
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
SPREADSHEET_ID = os.getenv("SPREADSHEET_ID")
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

client = OpenAI(api_key=OPENAI_API_KEY)

def get_creds():
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    return creds

def draft_personalized_hook(domain, key_contact):
    print(f"🕵️ Analyzing {domain} for {key_contact}...")
    prompt = f"""
    Target: {domain}
    Key Contact: {key_contact}
    Task: Write a 2-sentence cold outreach hook for LinkedIn. 
    Focus on how their agency's SEO portfolio can be 10x'd by our AI Content Factory.
    Tone: Professional, direct, NO AI FLUFF.
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

# --- THE EXECUTION LOOP ---
if __name__ == "__main__":
    creds = get_creds()
    service = build('sheets', 'v4', credentials=creds)
    
    # 1. Pull data from "Website agencies" tab
    # Range A2:C10 grabs Domain, Contact Email, and Key Contact for the first few rows
    range_name = 'Website agencies!A2:C6' 
    result = service.spreadsheets().values().get(spreadsheetId=SPREADSHEET_ID, range=range_name).execute()
    rows = result.get('values', [])

    for i, row in enumerate(rows):
        domain = row[0] if len(row) > 0 else "Unknown"
        contact_info = row[1] if len(row) > 1 else ""
        key_contact = row[2] if len(row) > 2 else "Team"
        
        # 2. Generate the AI Hook
        ai_hook = draft_personalized_hook(domain, key_contact)
        
        # 3. Write back to Column G (the first empty column in that sheet)
        # Column G is the 7th column. Index i+2 accounts for header and 0-indexing.
        write_range = f'Website agencies!G{i+2}'
        body = {'values': [[ai_hook]]}
        service.spreadsheets().values().update(
            spreadsheetId=SPREADSHEET_ID, 
            range=write_range,
            valueInputOption="USER_ENTERED", 
            body=body
        ).execute()
        
        print(f"✅ Updated Row {i+2} in Google Sheets")
        time.sleep(1) # Safety delay