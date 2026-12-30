from flask import Flask, render_template, request
import pandas as pd
import joblib
import os

# Project paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Connect frontend folders
app = Flask(
    __name__,
    template_folder="../../frontend/templates",
    static_folder="../../frontend/static"
)

# Load trained ML models
linear_model = joblib.load(
    os.path.join(BASE_DIR, "linear_regression_model.pkl")
)

logistic_model = joblib.load(
    os.path.join(BASE_DIR, "logistic_regression_model.pkl")
)


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Weather prediction
@app.route("/predict", methods=["POST"])
def predict():

    try:
        # Get values from website
        tavg = float(request.form["tavg"])
        tmin = float(request.form["tmin"])
        tmax = float(request.form["tmax"])
        prcp = float(request.form["prcp"])

        # Validate input
        if not (tmin <= tavg <= tmax and prcp >= 0):
            return render_template(
                "index.html",
                error="Please enter valid weather values."
            )

        # Prepare input for ML models
        data = pd.DataFrame({
            "tavg": [tavg],
            "tmin": [tmin],
            "tmax": [tmax],
            "prcp": [prcp]
        })

        # Predict temperature
        temperature = linear_model.predict(data)[0]

        # Predict rainfall
        rain = logistic_model.predict(data)[0]

        probability = logistic_model.predict_proba(data)[0][1]

        if rain == 1:
            rain_result = "At least 1 mm rainfall expected"
        else:
            rain_result = "Below 1 mm rainfall expected"

        # Send results to webpage
        return render_template(
            "index.html",
            temperature=round(float(temperature), 2),
            probability=round(float(probability) * 100, 2),
            rain_result=rain_result
        )

    except (ValueError, KeyError):
        return render_template(
            "index.html",
            error="Please enter valid numeric values."
        )


if __name__ == "__main__":
    app.run(debug=True)