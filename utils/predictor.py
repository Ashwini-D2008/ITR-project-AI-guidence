# ============================================================
# AI Career & Study Path Assistant
# Career Predictor
# ============================================================

import joblib
from utils.preprocessing import preprocess_input

# ------------------------------------------------------------
# Load Model
# ------------------------------------------------------------

model = joblib.load("models/career_model.pkl")

encoders = joblib.load("models/label_encoders.pkl")


# ------------------------------------------------------------
# Predict Career Category
# ------------------------------------------------------------

def predict_career(
    education,
    cgpa,
    interest,
    skill_level,
    preferred_field
):

    # --------------------------------------------
    # Preprocess User Input
    # --------------------------------------------

    data = preprocess_input(
        education,
        cgpa,
        interest,
        skill_level,
        preferred_field
    )

    # --------------------------------------------
    # Prediction
    # --------------------------------------------

    prediction = model.predict(data)

    # --------------------------------------------
    # Decode Prediction
    # --------------------------------------------

    career_category = encoders["Career_Category"].inverse_transform(
        prediction
    )[0]

    return career_category