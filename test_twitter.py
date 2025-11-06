import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Read token from .env
bearer_token = os.getenv("TWITTER_BEARER_TOKEN")

# --- Debug helper ---
if not bearer_token:
    print("❌ ERROR: No bearer token found. Please add it to your .env file.")
    print('Example line:\nTWITTER_BEARER_TOKEN=AAAAAAAAAAAAAAAAAAAAAD8i5QEAAAAA6OrqeeQnGd7oKSCxhUTp8EBbj7Q%3DorhKR9kpE84qUbSZSrEVSAj69HnsHT1ytARezei7m5mZrRkDKL')
    exit(1)

print("✅ Bearer token loaded successfully!")

# --- Twitter API Request ---
headers = {"Authorization": f"Bearer {bearer_token}"}
query = "disaster india"
url = f"https://api.twitter.com/2/tweets/search/recent?query={query}&max_results=10"

print("🔍 Connecting to Twitter API...")

try:
    response = requests.get(url, headers=headers)
except Exception as e:
    print("❌ Connection error:", e)
    exit(1)

# --- Handle API response ---
if response.status_code == 200:
    data = response.json()
    print("✅ Twitter API connected successfully!\n")

    if "data" in data:
        print("📢 Latest Tweets about disasters in India:\n")
        for tweet in data["data"]:
            print("-", tweet["text"], "\n")
    else:
        print("⚠️ No tweets found for the given query.")
else:
    print(f"❌ Error: {response.status_code}")
    print("Details:", response.text)

