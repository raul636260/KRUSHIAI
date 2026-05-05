import pandas as pd
import joblib

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("karnataka_crop_dataset_V2.csv")

# Drop unnecessary columns
df = df.drop(["district", "region"], axis=1)

# Create separate encoders
soil_encoder = LabelEncoder()
season_encoder = LabelEncoder()
label_encoder = LabelEncoder()

# Encode categorical data
df["soil_type"] = soil_encoder.fit_transform(df["soil_type"])
df["season"] = season_encoder.fit_transform(df["season"])
df["label"] = label_encoder.fit_transform(df["label"])

# Features and target
X = df.drop("label", axis=1)
y = df["label"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Accuracy
y_pred = model.predict(X_test)
print("✅ Accuracy:", accuracy_score(y_test, y_pred))

# Save model + encoders
joblib.dump(model, "model.pkl")
joblib.dump(soil_encoder, "soil_encoder.pkl")
joblib.dump(season_encoder, "season_encoder.pkl")
joblib.dump(label_encoder, "label_encoder.pkl")

print("✅ Model and encoders saved!")