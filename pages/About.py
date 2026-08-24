# ============================================================
# AI Career & Study Path Assistant
# About Page
# ============================================================

import streamlit as st

st.title("ℹ️ About Project")

st.markdown("---")

# ============================================================
# Project
# ============================================================

st.header("🎓 Project Name")

st.success("AI Career & Study Path Assistant")

st.markdown("---")

# ============================================================
# Objective
# ============================================================

st.header("🎯 Objective")

st.write("""
The AI Career & Study Path Assistant helps students choose the most
suitable career based on their Education, CGPA, Interest,
Skill Level and Preferred Field.

The system predicts the career category using Machine Learning
and provides complete career guidance.
""")

st.markdown("---")

# ============================================================
# Features
# ============================================================

st.header("✨ Features")

st.write("""
✅ AI Career Prediction

✅ Career Recommendation

✅ Required Skills

✅ Recommended Courses

✅ Certifications

✅ Salary Prediction

✅ Learning Roadmap

✅ Dashboard Analytics
""")

st.markdown("---")

# ============================================================
# Technologies
# ============================================================

st.header("🛠 Technologies Used")

tech = [

    "Python",

    "Streamlit",

    "Scikit-Learn",

    "Random Forest",

    "Pandas",

    "NumPy",

    "Plotly",

    "Joblib"

]

for t in tech:

    st.write("✔", t)

st.markdown("---")


# ============================================================
# Future Scope
# ============================================================

st.header("🚀 Future Scope")

future = [

    "AI Chatbot Career Guidance",

    "Resume Analyzer",

    "Job Recommendation",

    "Interview Preparation",

    "Voice Assistant",

    "Scholarship Recommendation",

    "College Recommendation",

    "AI Learning Assistant"

]

for item in future:

    st.write("➡", item)

st.markdown("---")

st.success("Thank You for using AI Career & Study Path Assistant ❤️")