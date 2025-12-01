import requests
import zipfile
import io
import pandas as pd
import os

# Path where we'll save the CSV
CSV_PATH = "umbrella_urls.csv"

url = "http://s3-us-west-1.amazonaws.com/umbrella-static/top-1m.csv.zip"
resp = requests.get(url)
   

with zipfile.ZipFile(io.BytesIO(resp.content)) as zf:
        csv_name = zf.namelist()[0]
        # Read only the domain column (column 1, zero-indexed)
        df = pd.read_csv(zf.open(csv_name), names=["rank", "domain"], usecols=["domain"])
    
    # Create clean URLs and save
df['url'] = "http://" + df['domain']
df[['url']].to_csv(CSV_PATH, index=False)
print(f"Saved {len(df):,} URLs to {CSV_PATH}")
