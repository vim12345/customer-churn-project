import pickle
import pandas as pd

model = pickle.load(open("../churn_model.pkl", "rb"))
scaler = pickle.load(open("../scaler.pkl", "rb"))
features = pickle.load(open("../features.pkl", "rb"))

# Example input
data = pd.DataFrame([[12, 50, 1000, 1, 1]], columns=features)

data_scaled = scaler.transform(data)

prediction = model.predict(data_scaled)

print("Prediction:", prediction)