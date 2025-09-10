import pandas as pd
import re
from urllib.parse import urlparse

# Load your combined dataset
df = pd.read_csv("combined_legitimate_and_phishing.csv")

# Suspicious keywords often found in phishing
suspicious_keywords = ["login", "verify", "update", "secure", "account", "bank", "confirm"]

def extract_features(url):
    features = {}
    parsed = urlparse(url)
    
    # Lengths
    features["url_length"] = len(url)
    features["domain_length"] = len(parsed.netloc)
    features["path_length"] = len(parsed.path)
    
    # Special chars
    features["count_dot"] = url.count(".")
    features["count_hyphen"] = url.count("-")
    features["count_at"] = url.count("@")
    features["count_question"] = url.count("?")
    features["count_equal"] = url.count("=")
    features["count_slash"] = url.count("/")
    
    # Digits and uppercase
    features["count_digits"] = sum(c.isdigit() for c in url)
    features["count_uppercase"] = sum(c.isupper() for c in url)
    
    # Uses IP instead of domain
    features["uses_ip"] = 1 if re.match(r"^\d+\.\d+\.\d+\.\d+$", parsed.netloc) else 0
    
    # Keyword presence
    features["has_suspicious_keyword"] = 1 if any(k in url.lower() for k in suspicious_keywords) else 0
    
    # HTTPS check
    features["https"] = 1 if parsed.scheme == "https" else 0
    
    return features

# Apply feature extraction
feature_df = df["url"].apply(extract_features).apply(pd.Series)

# Keep URL + features + label
final_df = pd.concat([df["url"], feature_df, df["label"]], axis=1)

# Save features dataset
final_df.to_csv("url_features.csv", index=False)

print("Features extracted:", final_df.shape)
print(final_df.head())
