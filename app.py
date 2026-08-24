# ============================================================
# AI Career & Study Path Assistant
# Main Application
# ============================================================

import streamlit as st

# ------------------------------------------------------------
# Page Configuration
# ------------------------------------------------------------

st.set_page_config(
    page_title="AI Career & Study Path Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ------------------------------------------------------------
# Load CSS
# ------------------------------------------------------------

def load_css():
    try:
        with open("assets/style.css", "r", encoding="utf-8") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )
    except FileNotFoundError:
        pass

load_css()

# ------------------------------------------------------------
# Sidebar
# ------------------------------------------------------------

user_name = "Student"

with st.sidebar:

    st.image(
        "https://img.icons8.com/color/480/artificial-intelligence.png",
        width=120
    )

    st.title("🎓 AI Career")

    st.success(f"👋 Welcome, {user_name}")

    st.markdown("---")

    st.info("""
    ### 🤖 AI Model

    **Algorithm:** Random Forest

    **Dataset:** 120,679 Records

    **Accuracy:** 93.41%
    """)

    st.markdown("---")

    st.write("### 📌 Project")
    st.write("AI Career & Study Path Assistant")

    st.markdown("---")

# ------------------------------------------------------------
# Hero Banner
# ------------------------------------------------------------

st.markdown("""
<div class="hero">
<h1>🎓 AI Career & Study Path Assistant</h1>

<p>
Discover the best career using Artificial Intelligence,
Machine Learning and personalized study roadmaps.
</p>

</div>
""", unsafe_allow_html=True)

# ------------------------------------------------------------
# Welcome Card
# ------------------------------------------------------------

st.markdown(f"""
<div class="card">

<h2>👋 Welcome, {user_name}</h2>

<p>

AI Career & Study Path Assistant helps students choose
the best career using Machine Learning.

</p>

<hr>

<h3>Features</h3>

✅ Career Prediction

✅ Study Roadmap

✅ Required Skills

✅ Certifications

✅ Salary Insights

✅ Download PDF Report

</div>
""", unsafe_allow_html=True)

# ------------------------------------------------------------
# Features
# ------------------------------------------------------------

st.subheader("✨ Project Statistics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Dataset", "120,679")

with col2:
    st.metric("Algorithm", "Random Forest")

with col3:
    st.metric("Accuracy", "93.41%")

# ------------------------------------------------------------
# AI Services
# ------------------------------------------------------------

st.markdown("---")

st.subheader("🚀 AI Services")

col1, col2 = st.columns(2)

with col1:

    st.info("""
### 🤖 Career Prediction

Predict your best career using
Artificial Intelligence and
Machine Learning.
""")

    st.info("""
### 📚 Study Roadmap

Get a complete roadmap from
beginner to professional level.
""")

    st.info("""
### 📖 Recommended Courses

Find the best online and offline
courses for your career.
""")

with col2:

    st.success("""
### 💰 Salary Insights

Know the expected salary range
for your future career.
""")

    st.success("""
### 📜 Certifications

Get the best certification
recommendations.
""")

    st.success("""
### 🎯 Skill Development

Discover important technical
and soft skills.
""")

# ------------------------------------------------------------
# Dashboard Statistics
# ------------------------------------------------------------

st.markdown("---")

st.subheader("📊 Dashboard")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("Students", "120K+")

with c2:
    st.metric("Careers", "120+")

with c3:
    st.metric("Courses", "500+")

with c4:
    st.metric("Certifications", "250+")

# ------------------------------------------------------------
# Why Choose Us
# ------------------------------------------------------------

st.markdown("---")

st.subheader("⭐ Why Choose AI Career Assistant?")

left, right = st.columns(2)

with left:

    st.markdown("""
### 🎓 Smart Career Prediction

✔ AI Based Prediction

✔ Accurate Recommendation

✔ Personalized Result

✔ ML Powered Model
""")

with right:

    st.markdown("""
### 📚 Complete Guidance

✔ Learning Roadmap

✔ Required Skills

✔ Best Courses

✔ Certification Guide
""")

# ------------------------------------------------------------
# How To Use
# ------------------------------------------------------------

st.markdown("---")

st.subheader("🚀 How To Use")

st.markdown("""

### Step 1
Open **Career Prediction**

### Step 2
Fill all required details.

### Step 3
Click **Predict Career**

### Step 4
View Career Recommendation.

### Step 5
Download PDF Report.

""")

# ------------------------------------------------------------
# Project Highlights
# ------------------------------------------------------------

st.markdown("---")

st.subheader("🌟 Project Highlights")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
### 🤖 AI Powered

- Machine Learning
- Random Forest Model
- High Accuracy
- Fast Prediction
""")

with col2:
    st.markdown("""
### 📚 Learning Support

- Personalized Roadmap
- Required Skills
- Best Courses
- Certifications
""")

with col3:
    st.markdown("""
### 📈 Career Growth

- Career Recommendation
- Salary Insights
- Industry Guidance
- Future Opportunities
""")


# ------------------------------------------------------------
# Technologies Used
# ------------------------------------------------------------

st.markdown("---")

st.subheader("🛠️ Technologies Used")

tech1, tech2, tech3, tech4 = st.columns(4)

with tech1:
    st.metric("Frontend", "Streamlit")

with tech2:
    st.metric("Backend", "Python")

with tech3:
    st.metric("AI Model", "Random Forest")

# ------------------------------------------------------------
# Footer
# ------------------------------------------------------------

st.markdown("---")

st.markdown("""
<div style="text-align:center;padding:20px;">
<h3>🎓 AI Career & Study Path Assistant</h3>

<p>
Helping students make smarter career decisions using
Artificial Intelligence and Machine Learning.
</p>

<p>
❤️ Developed by <b>Keras Che Kalakar</b>
</p>

<p>
© 2026 All Rights Reserved
</p>

</div>
""", unsafe_allow_html=True)
