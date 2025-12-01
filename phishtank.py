import requests
import pandas as pd
import re
from urllib.parse import urlparse

# ----------------------------
# Step 1: Fetch PhishTank feed
# ----------------------------
url = "http://data.phishtank.com/data/online-valid.json"

response = requests.get(url)

if response.status_code == 200:
    phishing_data = response.json()
    phishing_urls = [item["url"] for item in phishing_data]
    print(f"Fetched {len(phishing_urls)} phishing URLs from PhishTank")
else:
    print("Failed to fetch data from PhishTank")
    phishing_urls = []

# Save raw URLs into a CSV
df_urls = pd.DataFrame(phishing_urls, columns=["url"])
df_urls.to_csv("phishtank_urls.csv", index=False)
print("Saved phishing URLs to phishtank_urls.csv")

