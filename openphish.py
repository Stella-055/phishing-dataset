import requests
import pandas as pd
import re
from urllib.parse import urlparse

# ----------------------------
# Step 1: Fetch OpenPhish URLs
# ----------------------------
url = "https://openphish.com/feed.txt"
response = requests.get(url)

if response.status_code == 200:
    phishing_urls = response.text.splitlines()
    print(f"Fetched {len(phishing_urls)} phishing URLs")
else:
    print("Failed to fetch data from OpenPhish")
    phishing_urls = []

# Save raw URLs into a CSV
df_urls = pd.DataFrame(phishing_urls, columns=["url"])
df_urls.to_csv("openphish_urls.csv", index=False)

print("Saved phishing URLs to openphish_urls.csv")

