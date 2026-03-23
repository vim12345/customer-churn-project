import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import pickle

# Load data
df = pd.read_csv("../data/data.csv")

# Encode categorical
le = LabelEncoder()
for col in df.columns:
    if df[col].dtype == "object":
        df[col] = le.fit_transform(df[col])

# Split
X = df.drop("Churn", axis=1)
y = df["Churn"]

# Save feature names
feature_names = X.columns.tolist()

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Scale
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Save everything
pickle.dump(model, open("../churn_model.pkl", "wb"))
pickle.dump(scaler, open("../scaler.pkl", "wb"))
pickle.dump(feature_names, open("../features.pkl", "wb"))

# Evaluate
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))
