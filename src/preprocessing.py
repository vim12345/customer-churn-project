import pandas as pd
from sklearn.preprocessing import LabelEncoder

def preprocess(df):
    df = df.copy()
    le = LabelEncoder()
    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = le.fit_transform(df[col])
    return df
