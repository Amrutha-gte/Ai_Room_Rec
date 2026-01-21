import pandas as pd
import joblib
import os
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor

# =========================
# Load dataset
# =========================
df = pd.read_csv("ai.csv")

# =========================
# Input & Output columns
# =========================
INPUT_COLS = [
    "purpose_of_stay",
    "health_condition",
    "room_preference",
    "budget_per_day",
    "stay_duration"
]

OUTPUT_ROOM = "recommended_room_type"
OUTPUT_PACKAGE = "recommended_package"
OUTPUT_DURATION = "recommended_duration"

# =========================
# Encode categorical columns
# =========================
encoders = {}
categorical_cols = [
    "purpose_of_stay",
    "health_condition",
    "room_preference",
    "recommended_room_type",
    "recommended_package"
]

for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le

# =========================
# Prepare training data
# =========================
X = df[INPUT_COLS]
y_room = df[OUTPUT_ROOM]
y_package = df[OUTPUT_PACKAGE]
y_duration = df[OUTPUT_DURATION]

# =========================
# Train models
# =========================
room_model = RandomForestClassifier(n_estimators=200, random_state=42)
package_model = RandomForestClassifier(n_estimators=200, random_state=42)
duration_model = RandomForestRegressor(n_estimators=200, random_state=42)

room_model.fit(X, y_room)
package_model.fit(X, y_package)
duration_model.fit(X, y_duration)

# =========================
# Save models
# =========================
os.makedirs("models", exist_ok=True)

joblib.dump(room_model, "models/room_model.pkl")
joblib.dump(package_model, "models/package_model.pkl")
joblib.dump(duration_model, "models/duration_model.pkl")
joblib.dump(encoders, "models/encoders.pkl")

print("✅ AI Retreat Recommendation models trained successfully")
