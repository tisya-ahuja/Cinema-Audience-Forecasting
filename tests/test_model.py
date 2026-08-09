import joblib

MODEL_PATH = "model/cinema_audience_model.pkl"

model = joblib.load(MODEL_PATH)

print("Model loaded successfully!")
print(type(model))
print(model)