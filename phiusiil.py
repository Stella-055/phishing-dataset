import os
import pandas as pd
import kagglehub

CSV_PATH = "phiusiil_urls.csv"
path = kagglehub.dataset_download("ndarvind/phiusiil-phishing-url-dataset")
 
# Find the main CSV file (usually ends with .csv)
csv_file = [f for f in os.listdir(path) if f.endswith(".csv") and "PhiUSIIL" in f][0]
csv_fullpath = os.path.join(path, csv_file)
df_phi = pd.read_csv(csv_fullpath, usecols=['URL', 'label'])

    # Clean and rename
df_phi = df_phi.rename(columns={'URL': 'url'})

    
    # label = 1 → phishing
    # label = 0 → legitimate
    # So we invert it to make label=1 mean phishing (common convention)
df_phi['label'] = df_phi['label'].apply(lambda x: 1 if x == 0 else 0)

# Save only what we need
df_phi[['url', 'label']].to_csv(CSV_PATH, index=False)
print("PhiUSIIL dataset processed and saved to", CSV_PATH)
print("Sample data:")
print(df_phi.head())