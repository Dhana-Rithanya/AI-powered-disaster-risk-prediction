import pickle
import numpy as np

with open("model/disaster_model.pkl", "rb") as f:
    model = pickle.load(f)

# Disaster-specific feature weights
DISASTER_WEIGHTS = {
    "Flood": {"rainfall": 2.0, "temperature": 0.5, "humidity": 1.5, "wind_speed": 0.8},
    "Cyclone": {"rainfall": 1.2, "temperature": 0.7, "humidity": 1.3, "wind_speed": 2.5},
    "Heatwave": {"rainfall": 0.3, "temperature": 2.5, "humidity": 0.8, "wind_speed": 0.4}
}

# Safety recommendations
RECOMMENDATIONS = {
    "Flood": {
        "High": "Evacuate immediately to higher ground. Avoid walking/driving through flood water. Monitor emergency alerts.",
        "Medium": "Stay alert. Prepare emergency kit. Avoid low-lying areas. Monitor weather updates closely.",
        "Low": "Stay informed. Keep emergency supplies ready. Know your evacuation routes."
    },
    "Cyclone": {
        "High": "Seek shelter immediately. Stay indoors away from windows. Secure loose objects. Follow evacuation orders.",
        "Medium": "Prepare to shelter. Secure outdoor items. Stock emergency supplies. Monitor storm path.",
        "Low": "Stay updated on weather conditions. Review emergency plans. Charge devices."
    },
    "Heatwave": {
        "High": "Stay indoors in air conditioning. Drink plenty of water. Avoid strenuous activities. Check on vulnerable people.",
        "Medium": "Limit outdoor activities. Stay hydrated. Wear light clothing. Seek shade when outside.",
        "Low": "Stay hydrated. Avoid peak sun hours. Wear sunscreen and light clothing."
    }
}

def calculate_risk_level(probability):
    if probability > 70:
        return "High"
    elif probability > 40:
        return "Medium"
    return "Low"

def predict_disaster(data):
    weights = DISASTER_WEIGHTS.get(data.disaster_type, DISASTER_WEIGHTS["Flood"])
    
    # Apply disaster-specific weights
    features = np.array([[
        data.rainfall * weights["rainfall"],
        data.temperature * weights["temperature"],
        data.humidity * weights["humidity"],
        data.wind_speed * weights["wind_speed"]
    ]])

    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0][1] * 100
    risk_level = calculate_risk_level(probability)
    
    # Get feature importances
    feature_importance = {
        "rainfall": float(model.feature_importances_[0] * weights["rainfall"]),
        "temperature": float(model.feature_importances_[1] * weights["temperature"]),
        "humidity": float(model.feature_importances_[2] * weights["humidity"]),
        "wind_speed": float(model.feature_importances_[3] * weights["wind_speed"])
    }
    
    # Normalize importances
    total = sum(feature_importance.values())
    feature_importance = {k: round((v/total)*100, 1) for k, v in feature_importance.items()}

    return {
        "disaster_type": data.disaster_type,
        "risk_level": risk_level,
        "risk_probability": round(probability, 2),
        "model_prediction": int(prediction),
        "feature_importance": feature_importance,
        "recommendation": RECOMMENDATIONS[data.disaster_type][risk_level]
    }