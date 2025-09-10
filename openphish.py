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
df_urls.to_csv("phishing_urls2.csv", index=False)
print("Saved phishing URLs to phishing_urls.csv")

# ---------------------------------
# Step 2: Extract URL-based features
# ---------------------------------
def extract_features(url):
    features = {}
    
    # Length of URL
    features['url_length'] = len(url)
    
    # Number of dots
    features['num_dots'] = url.count('.')
    
    # Presence of '@'
    features['has_at_symbol'] = int('@' in url)
    
    # Presence of '-'
    features['has_dash'] = int('-' in url)
    
    # Check if domain is an IP address
    domain = urlparse(url).netloc
    features['is_ip'] = int(bool(re.match(r'^\d+\.\d+\.\d+\.\d+$', domain)))
    
    # HTTPS present
    features['https'] = int(urlparse(url).scheme == 'https')
    
    # Suspicious keywords
    suspicious_keywords = ["login", "verify", "secure", "update", "account", "banking"]
    features['has_suspicious_keyword'] = int(any(word in url.lower() for word in suspicious_keywords))
    
    return features

# Apply feature extraction
features_list = [extract_features(u) for u in phishing_urls]

df_features = pd.DataFrame(features_list)
df_features["url"] = phishing_urls
df_features["label"] = 1  # 1 = phishing

# Save features to CSV
df_features.to_csv("phishing_features2.csv", index=False)
print("Saved phishing features to phishing_features.csv")
