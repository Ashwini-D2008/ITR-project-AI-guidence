# ============================================================
# AI Career & Study Path Assistant
# Dashboard
# ============================================================

import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Dashboard")

st.markdown("---")

# ------------------------------------------------------------
# Load Dataset
# ------------------------------------------------------------

df = pd.read_csv("datasets/career_dataset.csv")

st.success("Dataset Loaded Successfully")

st.markdown("---")

# ============================================================
# Dataset Information
# ============================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Students", len(df))

with col2:
    st.metric("Career Categories", df["Career_Category"].nunique())

with col3:
    st.metric("Education Types", df["Education"].nunique())

st.markdown("---")

# ============================================================
# Career Distribution
# ============================================================

st.subheader("📈 Career Category Distribution")

career_chart = px.bar(
    df["Career_Category"].value_counts().reset_index(),
    x="Career_Category",
    y="count",
    labels={
        "Career_Category": "Career Category",
        "count": "Students"
    },
    title="Career Category Distribution"
)

st.plotly_chart(career_chart, use_container_width=True)

# ============================================================
# Interest Distribution
# ============================================================

st.subheader("❤️ Interest Distribution")

interest_chart = px.pie(
    df,
    names="Interest",
    title="Interest Distribution"
)

st.plotly_chart(interest_chart, use_container_width=True)

# ============================================================
# Education Distribution
# ============================================================

st.subheader("🎓 Education Distribution")

education_chart = px.bar(
    df["Education"].value_counts().reset_index(),
    x="Education",
    y="count",
    labels={
        "Education": "Education",
        "count": "Students"
    },
    title="Education Distribution"
)

st.plotly_chart(education_chart, use_container_width=True)

# ============================================================
# Salary Distribution
# ============================================================

st.subheader("💰 Salary Distribution")

salary_chart = px.histogram(
    df,
    x="Salary_Range",
    title="Salary Distribution"
)

st.plotly_chart(salary_chart, use_container_width=True)

# ============================================================
# Match Score
# ============================================================

st.subheader("🎯 Match Score Distribution")

match_chart = px.histogram(
    df,
    x="Match_Score",
    nbins=20,
    title="Match Score"
)

st.plotly_chart(match_chart, use_container_width=True)

# ============================================================
# Dataset Preview
# ============================================================

st.subheader("📄 Dataset Preview")

st.dataframe(df.head(10), use_container_width=True)