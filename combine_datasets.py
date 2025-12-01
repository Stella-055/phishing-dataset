import requests
import pandas as pd
import zipfile
import io
import kagglehub
import os


#  Load OpenPhish dataset

df_openphish = pd.read_csv("openphish_urls.csv")   
df_openphish = df_openphish.rename(columns={df_openphish.columns[0]: "url"})
df_openphish["label"] = 1


#  Load PhishTank dataset

df_phishtank = pd.read_csv("phishtank_urls.csv") 
df_phishtank = df_phishtank.rename(columns={df_phishtank.columns[0]: "url"})
df_phishtank["label"] = 1


#  Fetch Umbrella Top Domains (legitimate)
df_umbrella = pd.read_csv("umbrella_urls.csv")
df_umbrella['label'] = 0  # legitimate

df_umbrella = df_umbrella[['url', 'label']].head(5000)  

#  Load PhiUSIIL dataset
df_phiusil = pd.read_csv("phiusiil_urls.csv")

#  Merge & shuffle
df_combined = pd.concat([ df_openphish, df_phishtank,df_umbrella, df_phiusil], ignore_index=True).sample(frac=1).reset_index(drop=True)
# Save combined dataset
df_combined.to_csv("combined_legitimate_and_phishing.csv", index=False)
print("Combined dataset ready:", df_combined.shape)

print(df_combined['label'].value_counts())


print((df_combined['label'].value_counts(normalize=True) * 100).round(2))