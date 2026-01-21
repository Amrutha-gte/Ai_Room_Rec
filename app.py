from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# =========================
# Load trained models
# =========================
room_model = joblib.load("models/room_model.pkl")
package_model = joblib.load("models/package_model.pkl")
duration_model = joblib.load("models/duration_model.pkl")
encoders = joblib.load("models/encoders.pkl")

# =========================
# Safe encoder (handles free text)
# =========================
def safe_encode(value, encoder):
    value = value.strip().title()
    if value in encoder.classes_:
        return encoder.transform([value])[0]
    else:
        # fallback to first known class
        return encoder.transform([encoder.classes_[0]])[0]

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":

        # =========================
        # Dropdown + Text handling
        # =========================
        purpose = (
            request.form["purpose_text"]
            if request.form["purpose"] == "Other"
            else request.form["purpose"]
        )

        health = (
            request.form["health_text"]
            if request.form["health"] == "Other"
            else request.form["health"]
        )

        room_pref = (
            request.form["room_text"]
            if request.form["room"] == "Other"
            else request.form["room"]
        )

        try:
            budget = int(request.form["budget"])
            duration = int(request.form["duration"])
        except (ValueError, KeyError):
            return render_template("index.html", result="<div class='error-message'>⚠️ Please fill in both budget and duration fields with valid numbers.</div>")

        # =========================
        # Prepare model input
        # =========================
        X = np.array([[
            safe_encode(purpose, encoders["purpose_of_stay"]),
            safe_encode(health, encoders["health_condition"]),
            safe_encode(room_pref, encoders["room_preference"]),
            budget,
            duration
        ]])

        # =========================
        # Predictions
        # =========================
        room_pred = room_model.predict(X)[0]
        package_pred = package_model.predict(X)[0]
        duration_pred = int(duration_model.predict(X)[0])

        room = encoders["recommended_room_type"].inverse_transform([room_pred])[0]
        package = encoders["recommended_package"].inverse_transform([package_pred])[0]

        # =========================
        # Generate enhanced recommendation
        # =========================
        def get_package_details(package, purpose):
            details = {
                "Ayurvedic Detox Program": {
                    "benefits": "Complete body detoxification, improved digestion, enhanced immunity, and renewed energy",
                    "activities": "Daily yoga sessions, herbal massages, meditation, customized diet plans, and detoxification therapies",
                    "expect": "Noticeable improvements in skin clarity, reduced bloating, better sleep quality, and overall vitality"
                },
                "Wellness Retreat": {
                    "benefits": "Stress reduction, mental clarity, emotional balance, and holistic healing",
                    "activities": "Guided meditation, nature walks, therapeutic workshops, healthy cuisine, and relaxation therapies",
                    "expect": "Reduced anxiety, improved mental focus, emotional stability, and a renewed sense of well-being"
                },
                "Yoga & Meditation Retreat": {
                    "benefits": "Physical flexibility, mental peace, spiritual growth, and body-mind harmony",
                    "activities": "Daily yoga practices, meditation sessions, breathing exercises, philosophical discussions, and mindful eating",
                    "expect": "Increased flexibility, better concentration, reduced stress, and enhanced spiritual awareness"
                },
                "Luxury Spa Experience": {
                    "benefits": "Ultimate relaxation, rejuvenation, beauty enhancement, and pampering",
                    "activities": "Signature spa treatments, aromatherapy, luxury massages, beauty therapies, and wellness consultations",
                    "expect": "Glowing skin, deep relaxation, stress relief, and a luxurious sense of well-being"
                }
            }
            return details.get(package, {
                "benefits": "Personalized wellness benefits based on your needs",
                "activities": "Customized wellness activities and therapies",
                "expect": "Positive transformation and improved well-being"
            })

        def get_room_details(room):
            details = {
                "AC Wellness Room": "Climate-controlled comfort with modern amenities, perfect for year-round wellness",
                "Non-AC Wellness Room": "Natural ventilation with eco-friendly design, promoting connection with nature",
                "Deluxe Room": "Premium accommodations with enhanced comfort, spacious design, and luxury amenities",
                "Private Villa": "Exclusive private residence with personalized service, garden views, and complete privacy"
            }
            return details.get(room, "Comfortable accommodations designed for your wellness journey")

        package_info = get_package_details(package, purpose)
        room_info = get_room_details(room)

        # Generate simplified but styled recommendation
        result = f"""
            <div class="recommendation-header">
                🎯 Personalized Recommendation for {purpose}
            </div>

            <div class="recommendation-main">
                <div class="accommodation-section">
                    <h3>🏨 Accommodation</h3>
                    <p class="highlight-text">{duration_pred}-day stay in our {room}</p>
                    <p class="description-text">{room_info}</p>
                </div>

                <div class="program-section">
                    <h3>🌿 Wellness Program</h3>
                    <p class="highlight-text">{package}</p>
                    <p class="description-text">{package_info['benefits']}</p>
                </div>

                <div class="investment-section">
                    <h3>💰 Investment</h3>
                    <p class="investment-amount">₹{budget}/day × {duration_pred} days = ₹{budget * duration_pred} total</p>
                </div>

                <div class="personalized-note">
                    🌟 This program is specifically tailored to your wellness goals and preferences.
                </div>
            </div>
        """

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
