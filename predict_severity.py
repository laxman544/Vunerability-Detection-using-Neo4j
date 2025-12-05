import pandas as pd
from joblib import load
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv("../data/new_vulns.csv")
df["length"] = df["description"].astype(str).apply(len)

model = load("../models/severity_model.joblib")

pred = model.predict(df[["length"]])
df["predicted_severity"] = pred

df.to_csv("../data/predicted_vulnerabilities.csv", index=False)
print("Predictions saved!")
