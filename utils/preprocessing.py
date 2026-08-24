# ============================================================
# AI Career & Study Path Assistant
# Preprocessing User Input
# ============================================================

import joblib
import pandas as pd

# ------------------------------------------------------------
# Load Label Encoders
# ------------------------------------------------------------

encoders = joblib.load("models/label_encoders.pkl")


# ------------------------------------------------------------
# Preprocess Input
# ------------------------------------------------------------

def preprocess_input(
    education,
    cgpa,
    interest,
    skill_level,
    preferred_field
):

    data = pd.DataFrame({

        "Education": [education],

        "CGPA": [cgpa],

        "Interest": [interest],

        "Skill_Level": [skill_level],

        "Preferred_Field": [preferred_field]

    })

    # --------------------------------------------------------
    # Encode Categorical Columns
    # --------------------------------------------------------

    categorical_columns = [

        "Education",

        "Interest",

        "Skill_Level",

        "Preferred_Field"

    ]

    for column in categorical_columns:

        encoder = encoders[column]

        data[column] = encoder.transform(data[column])

    return data