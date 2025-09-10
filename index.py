import requests
import pandas as pd
import zipfile
import io
import kagglehub
import os

# ----------------------------
# 1. Load OpenPhish dataset
# ----------------------------
df_openphish = pd.read_csv("openphish_urls.csv")   
df_openphish = df_openphish.rename(columns={df_openphish.columns[0]: "url"})
df_openphish["label"] = 1

# ----------------------------
# 2. Load PhishTank dataset
# ----------------------------
df_phishtank = pd.read_csv("phishtank_urls.csv") 
df_phishtank = df_phishtank.rename(columns={df_phishtank.columns[0]: "url"})
df_phishtank["label"] = 1

# ----------------------------
# 3. Fetch Umbrella Top Domains (legitimate)
url = "http://s3-us-west-1.amazonaws.com/umbrella-static/top-1m.csv.zip"
resp = requests.get(url)
zf = zipfile.ZipFile(io.BytesIO(resp.content))
df_umbrella = pd.read_csv(zf.open(zf.namelist()[0]), names=["rank", "domain"])
df_umbrella['url'] = df_umbrella['domain'].apply(lambda d: f"http://{d}/")
df_umbrella['label'] = 0  # legitimate

df_umbrella = df_umbrella[['url', 'label']].head(5000)  

# 4. Load PhiUSIIL dataset
path = kagglehub.dataset_download("ndarvind/phiusiil-phishing-url-dataset")

print("Path to dataset files:", path)
print(os.listdir(path))
df_phi = pd.read_csv(os.path.join(path, "PhiUSIIL_Phishing_URL_Dataset.csv"))

df_phi = df_phi[['URL', 'label']].rename(columns={'URL': 'url'})
df_phi['label'] = df_phi['label'].apply(lambda x: 1 if x == 0 else 0)


# 3. Merge & shuffle
df_combined = pd.concat([ df_openphish, df_phishtank,df_umbrella, df_phi], ignore_index=True).sample(frac=1).reset_index(drop=True)
# Save combined dataset
df_combined.to_csv("combined_legitimate_and_phishing.csv", index=False)
print("Combined dataset ready:", df_combined.shape)

print(df_combined['label'].value_counts())


print((df_combined['label'].value_counts(normalize=True) * 100).round(2))