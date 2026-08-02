import joblib

model = joblib.load("models/temperature_model.pkl")

def predict_temperature(current, desired, hot, cold):
    return model.predict([[current,desired,hot,cold]])[0]