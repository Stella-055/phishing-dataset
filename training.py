import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve
import matplotlib.pyplot as plt
import pymrmr
from sklearn.feature_selection import VarianceThreshold

df = pd.read_csv("url_features.csv")

# Data cleaning

df = df.drop_duplicates()
df = df.dropna()

