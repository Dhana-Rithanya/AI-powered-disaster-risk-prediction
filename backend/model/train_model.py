import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pickle
import os

# Enhanced training data with more realistic disaster scenarios
data = {
    "rainfall": [50, 200, 300, 20, 400, 100, 250, 150, 350, 80, 500, 120, 280, 60, 450],
    "temperature": [30, 28, 26, 40, 25, 35, 27, 32, 24, 38, 23, 33, 26, 36, 25],
    "humidity": [60, 85, 90, 40, 95, 70, 88, 75, 92, 55, 98, 65, 87, 50, 94],
    "wind_speed": [10, 40, 60, 5, 70, 30, 50, 25, 65, 15, 80, 20, 55, 12, 75],
    "risk": [0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1]
}

df = pd.DataFrame(data)

X = df[["rainfall", "temperature", "humidity", "wind_speed"]]
y = df["risk"]

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# Create model directory if it doesn't exist
os.makedirs("model", exist_ok=True)

# Save model
with open("model/disaster_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✓ Model trained successfully!")
print(f"✓ Model saved to: model/disaster_model.pkl")
print(f"✓ Training samples: {len(df)}")
print(f"✓ Features: {list(X.columns)}")