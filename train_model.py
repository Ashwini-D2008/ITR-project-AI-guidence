# ============================================================
# AI Career & Study Path Assistant
# Train Machine Learning Model
# ============================================================

import os
import joblib
import pandas as pd

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# ============================================================
# Load Dataset
# ============================================================

print("=" * 60)
print("Loading Dataset...")
print("=" * 60)

df = pd.read_csv("datasets/career_dataset.csv")

print("Dataset Loaded Successfully")
print("Shape :", df.shape)

# ============================================================
# Check Missing Values
# ============================================================

print("\nChecking Missing Values...")

print(df.isnull().sum())

# Remove missing values if any

df.dropna(inplace=True)

print("\nDataset Shape :", df.shape)

# ============================================================
# Input Features
# ============================================================

FEATURES = [

    "Education",
    "CGPA",
    "Interest",
    "Skill_Level",
    "Preferred_Field"

]

TARGET = "Career_Category"

X = df[FEATURES].copy()

y = df[TARGET].copy()

# ============================================================
# Label Encoding
# ============================================================

print("\nEncoding Categorical Data...")

encoders = {}

for column in X.columns:

    if X[column].dtype == object:

        encoder = LabelEncoder()

        X[column] = encoder.fit_transform(X[column])

        encoders[column] = encoder

target_encoder = LabelEncoder()

y = target_encoder.fit_transform(y)

encoders["Career_Category"] = target_encoder

print("Encoding Completed")

# ============================================================
# Train Test Split
# ============================================================

print("\nSplitting Dataset...")

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.20,

    random_state=42,

    stratify=y

)

print("Training Records :", len(X_train))

print("Testing Records :", len(X_test))

# ============================================================
# Train Model
# ============================================================

print("\nTraining Random Forest Model...")

model = RandomForestClassifier(

    n_estimators=50,

    max_depth=15,

    random_state=42,

    n_jobs=-1

)

model.fit(X_train, y_train)

print("Training Completed")

# ============================================================
# Prediction
# ============================================================

print("\nPredicting...")

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\nAccuracy : {:.2f}%".format(accuracy * 100))

print("\nClassification Report\n")

print(

    classification_report(

        y_test,

        y_pred,

        zero_division=0

    )

)

# ============================================================
# Feature Importance
# ============================================================

print("\nFeature Importance\n")

importance = pd.DataFrame({

    "Feature": FEATURES,

    "Importance": model.feature_importances_

})

importance = importance.sort_values(

    by="Importance",

    ascending=False

)

print(importance)

# ============================================================
# Create models Folder
# ============================================================

os.makedirs("models", exist_ok=True)

# ============================================================
# Save Model
# ============================================================

joblib.dump(

    model,

    "models/career_model.pkl"

)

joblib.dump(

    encoders,

    "models/label_encoders.pkl"

)

print("\nModel Saved Successfully")

print("models/career_model.pkl")

print("models/label_encoders.pkl")

print("\nTraining Finished Successfully")

print("=" * 60)