import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

data = pd.read_csv("data/shower_data.csv")

print(data.columns)   # Print first

X = data[["CurrentTemp", "DesiredTemp", "HotValve", "ColdValve"]]
y = data["NextTemp"]

model = RandomForestRegressor()
model.fit(X, y)

joblib.dump(model, "models/temperature_model.pkl")

print("Model Saved")