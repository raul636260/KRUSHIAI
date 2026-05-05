import joblib
import pandas as pd

# Load model and encoders
model = joblib.load("model.pkl")
soil_encoder = joblib.load("soil_encoder.pkl")
season_encoder = joblib.load("season_encoder.pkl")
label_encoder = joblib.load("label_encoder.pkl")


def predict_crop(N, P, K, temp, humidity, ph, rainfall, soil_input, season_input):
    
    soil = soil_encoder.transform([soil_input])[0]
    season = season_encoder.transform([season_input])[0]

    input_data = pd.DataFrame(
        [[N, P, K, temp, humidity, ph, rainfall, soil, season]],
        columns=["N", "P", "K", "temperature", "humidity", "ph", "rainfall", "soil_type", "season"]
    )

    prediction = model.predict(input_data)
    crop = label_encoder.inverse_transform(prediction)

    return crop[0]


def fertilizer_advice(crop):
    crop = crop.lower()

    recommendations = {
        "rice": "Use compost + nitrogen-rich organic fertilizer",
        "wheat": "Use vermicompost and phosphorus-rich fertilizer",
        "maize": "Use balanced organic NPK mix",
        "cotton": "Use organic manure + potassium-rich fertilizer",
        "sugarcane": "Use compost + biofertilizers",
    }

    return recommendations.get(crop, "Use general organic compost and soil enrichment practices")