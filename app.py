from flask import Flask, render_template, request
import pickle
import pandas as pd
from pathlib import Path
import os

app = Flask(__name__)

MODEL_DIR = Path(__file__).resolve().parent / "model"
with (MODEL_DIR / "stress_model.pkl").open("rb") as stream:
    model = pickle.load(stream)
with (MODEL_DIR / "scaler.pkl").open("rb") as stream:
    scaler = pickle.load(stream)

STRESS_MAP = {
    1: "Very Low",
    2: "Low",
    3: "Moderate",
    4: "High",
    5: "Very High"
}

VALID_RANGE = range(1, 6)  # Features are rated 1–5


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        inputs = {name: int(request.form[name]) for name in scaler.feature_names_in_}
        if any(value not in VALID_RANGE for value in inputs.values()):
            raise ValueError("Each rating must be between 1 and 5.")
        scaled = scaler.transform(pd.DataFrame([inputs]))
        prediction = model.predict(scaled)[0]
        stress_label = STRESS_MAP.get(prediction, "Unknown")

        return render_template(
            "index.html",
            prediction=prediction,
            stress_label=stress_label
        )

    except (ValueError, KeyError) as e:
        return render_template(
            "index.html",
            error=f"Invalid input: {str(e)}. Please enter values between 1 and 5."
        ), 400
    except Exception:
        return render_template(
            "index.html",
            error="Something went wrong. Please try again."
        ), 500


if __name__ == "__main__":
    debug_mode = os.environ.get("FLASK_DEBUG", "False").lower() == "true"
    app.run(debug=debug_mode)
