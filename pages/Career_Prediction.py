# ============================================================
# AI Career & Study Path Assistant
# Career Prediction Page
# ============================================================

import streamlit as st

from utils.predictor import predict_career
from utils.recommendation import get_recommendation

# ------------------------------------------------------------
# Title
# ------------------------------------------------------------

st.title("🤖 AI Career Prediction")

st.markdown("---")

st.write("Fill all the details below to get AI Career Recommendation.")

# ------------------------------------------------------------
# User Inputs
# ------------------------------------------------------------

education = st.selectbox(

    "🎓 Select Education",

    [

        "Diploma AIML",
        "Diploma Computer",
        "Diploma IT",

        "B.Tech AIML",
        "B.Tech CSE",
        "B.Tech IT",

        "BCA",
        "MCA",

        "B.Com",
        "BBA",

        "LLB",

        "MBBS",
        "BDS",
        "B.Pharm",

        "BHM",

        "B.Sc Computer Science",

        "Mechanical Engineering",
        "Civil Engineering",
        "Electrical Engineering",
        "Electronics Engineering"

    ]

)

cgpa = st.slider(

    "📊 CGPA",

    5.0,

    10.0,

    7.5,

    0.1

)

interest = st.selectbox(

    "❤️ Interest",

    [

        "Artificial Intelligence",
        "Technology",
        "Cloud Computing",
        "Cyber Security",
        "Data Analytics",
        "Engineering",
        "Medical",
        "Finance",
        "Law",
        "Design",
        "Media",
        "Business",
        "Marketing",
        "Aviation",
        "Agriculture",
        "Science",
        "Education",
        "Defence",
        "Government Jobs",
        "Hospitality"

    ]

)

skill_level = st.selectbox(

    "💻 Skill Level",

    [

        "Beginner",

        "Intermediate",

        "Advanced"

    ]

)

preferred_field = st.selectbox(

    "🎯 Preferred Field",

    [

        "Artificial Intelligence",
        "Technology",
        "Cloud Computing",
        "Cyber Security",
        "Data Analytics",
        "Engineering",
        "Medical",
        "Finance",
        "Law",
        "Design",
        "Media",
        "Business",
        "Marketing",
        "Aviation",
        "Agriculture",
        "Science",
        "Education",
        "Defence",
        "Government Jobs",
        "Hospitality"

    ]

)

st.markdown("---")

# ------------------------------------------------------------
# Prediction
# ------------------------------------------------------------

if st.button("🚀 Predict Career", use_container_width=True):

    category = predict_career(

        education,

        cgpa,

        interest,

        skill_level,

        preferred_field

    )

    result = get_recommendation(category)

    st.success("Prediction Completed Successfully")

    st.markdown("---")

    st.subheader("🎯 Predicted Career Category")

    st.success(result["career_category"])

    st.subheader("💼 Recommended Career")

    st.info(result["career"])

    st.subheader("🛠 Required Skills")

    for skill in result["skills"]:

        st.write("✅", skill)

    st.subheader("🎓 Recommended Course")

    st.info(result["course"])

    st.subheader("📜 Certification")

    st.info(result["certification"])

    st.subheader("💰 Salary")

    st.success(result["salary"])

    st.subheader("🛣 Learning Roadmap")

    for step in result["roadmap"]:

        st.write("➡️", step)