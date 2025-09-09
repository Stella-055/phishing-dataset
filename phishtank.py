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

# ---------------------------------
# Step 2: Extract URL-based features
# ---------------------------------
def extract_features(url):
    features = {}
    
    features['url_length'] = len(url)
    features['num_dots'] = url.count('.')
    features['has_at_symbol'] = int('@' in url)
    features['has_dash'] = int('-' in url)
    
    domain = urlparse(url).netloc
    features['is_ip'] = int(bool(re.match(r'^\d+\.\d+\.\d+\.\d+$', domain)))
    features['https'] = int(urlparse(url).scheme == 'https')
    
    suspicious_keywords = ["login", "verify", "secure", "update", "account", "banking"]
    features['has_suspicious_keyword'] = int(any(word in url.lower() for word in suspicious_keywords))
    
    return features

# Apply feature extraction
features_list = [extract_features(u) for u in phishing_urls]

df_features = pd.DataFrame(features_list)
df_features["url"] = phishing_urls
df_features["label"] = 1  # phishing

# Save features to CSV
df_features.to_csv("phishtank_features.csv", index=False)
print("Saved phishing features to phishtank_features.csv")
