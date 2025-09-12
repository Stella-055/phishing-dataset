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

# Remove low variance features(constants)
selector = VarianceThreshold(threshold=0.01)
X_features = df.drop(columns=["url", "label"])
X_no_low_var = selector.fit_transform(X_features)
kept_cols = X_features.columns[selector.get_support()]

# Rebuild cleaned dataframe
df_clean = pd.concat([df[["url", "label"]].reset_index(drop=True),
                      pd.DataFrame(X_no_low_var, columns=kept_cols)], axis=1)

print("After cleaning:", df_clean.shape)
X = df_clean.drop(columns=["url", "label"])
y = df_clean["label"]


print("Dataset shape:", X.shape, "Labels:", y.shape)



# MRMR feature selection
df_for_mrmr = pd.concat([X, y], axis=1)
df_for_mrmr = df_for_mrmr.rename(columns={"label": "target"})


selected_features = pymrmr.mRMR(df_for_mrmr, 'MIQ', 20)

selected_features = [f for f in selected_features if f != "target"]
selected_features = list(dict.fromkeys(selected_features)) 
print("Selected features (MRMR):", selected_features)



X_mrmr = X[selected_features]


X_train, X_test, y_train, y_test = train_test_split(
    X_mrmr, y, test_size=0.2, random_state=42, stratify=y
)


#  Train with LASSO

lasso_model = LogisticRegression(penalty="l1", solver="liblinear", max_iter=1000)
lasso_model.fit(X_train, y_train)


y_pred = lasso_model.predict(X_test)
y_prob = lasso_model.predict_proba(X_test)[:, 1]

print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
print("ROC AUC Score:", roc_auc_score(y_test, y_prob))


coef = pd.Series(lasso_model.coef_[0], index=X_mrmr.columns)
important_features = coef[coef != 0].sort_values(key=abs, ascending=False)

print("\nFeatures kept by LASSO:\n", important_features)

fpr, tpr, _ = roc_curve(y_test, y_prob)
plt.figure(figsize=(6,4))
plt.plot(fpr, tpr, label=f"LASSO (AUC={roc_auc_score(y_test, y_prob):.2f})")
plt.plot([0,1],[0,1],'--',color='gray')
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("ROC Curve")
plt.legend()
plt.show()
