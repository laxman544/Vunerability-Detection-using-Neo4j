import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from joblib import dump

df = pd.read_csv("../data/vuln_training.csv")

df["length"] = df["description"].astype(str).apply(len)

le = LabelEncoder()
df["severity_encoded"] = le.fit_transform(df["severity"])

X = df[["length"]]
y = df["severity_encoded"]

model = DecisionTreeClassifier()
model.fit(X, y)

dump(model, "../models/severity_model.joblib")
print("Model trained and saved!")
