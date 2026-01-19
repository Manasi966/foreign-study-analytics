import os
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="Foreign Study Cost & Affordability Analytics",
    layout="wide"
)

# -------------------------------------------------
# TITLE
# -------------------------------------------------
st.title("Foreign Study Cost & Affordability Analytics")

st.write(
    "This system evaluates foreign study destinations using cost analytics, "
    "affordability ranking, and university recommendations."
)

# -------------------------------------------------
# LOAD DATA (ABSOLUTE PATH – SAFE)
# -------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

COUNTRIES_PATH = os.path.join(DATA_DIR, "countries_costs.csv")
UNIVERSITIES_PATH = os.path.join(DATA_DIR, "universities.csv")

try:
    countries_df = pd.read_csv(COUNTRIES_PATH)
    universities_df = pd.read_csv(UNIVERSITIES_PATH)
except Exception as e:
    st.error(f"Error loading CSV files: {e}")
    st.stop()

# -------------------------------------------------
# FEATURE ENGINEERING
# -------------------------------------------------
countries_df["total_cost_usd"] = (
    countries_df["avg_tuition_usd"]
    + countries_df["avg_living_usd"]
    + countries_df["visa_cost_usd"]
    - countries_df["part_time_income_usd"]
)

# Improved affordability formula
countries_df["affordability_score"] = (
    (
        countries_df["part_time_income_usd"]
        + (countries_df["avg_tuition_usd"] * countries_df["scholarship_probability"])
    )
    / (
        countries_df["avg_tuition_usd"]
        + countries_df["avg_living_usd"]
        + countries_df["visa_cost_usd"]
    )
) * 100

# Country ranking
countries_df["rank"] = (
    countries_df["affordability_score"]
    .rank(ascending=False, method="dense")
    .astype(int)
)

# University tuition ranking
universities_df["tuition_rank"] = (
    universities_df["tuition_usd"]
    .rank(method="dense")
    .astype(int)
)

# -------------------------------------------------
# SIDEBAR FILTERS
# -------------------------------------------------
st.sidebar.header("User Preferences")

max_budget = st.sidebar.slider(
    "Maximum Total Budget (USD)",
    min_value=5000,
    max_value=60000,
    value=30000,
    step=1000
)

min_score = st.sidebar.slider(
    "Minimum Affordability Score",
    min_value=0,
    max_value=150,
    value=40
)

# -------------------------------------------------
# FILTERED COUNTRIES
# -------------------------------------------------
filtered_countries = countries_df[
    (countries_df["total_cost_usd"] <= max_budget)
    & (countries_df["affordability_score"] >= min_score)
].sort_values("rank")

# -------------------------------------------------
# TOP COUNTRY RANKINGS
# -------------------------------------------------
st.subheader("Top Ranked Countries for Foreign Study")

st.dataframe(
    filtered_countries[
        [
            "rank",
            "country",
            "affordability_score",
            "total_cost_usd",
            "avg_tuition_usd",
            "avg_living_usd",
        ]
    ].head(10),
    use_container_width=True,
)

# -------------------------------------------------
# VISUALIZATION – AFFORDABILITY SCORE
# -------------------------------------------------
st.subheader("Affordability Score Comparison (Top Countries)")

fig1, ax1 = plt.subplots(figsize=(10, 5))
ax1.barh(
    filtered_countries["country"].head(10),
    filtered_countries["affordability_score"].head(10),
)
ax1.set_xlabel("Affordability Score")
ax1.set_ylabel("Country")
ax1.invert_yaxis()

st.pyplot(fig1)

# -------------------------------------------------
# BUDGET-BASED RECOMMENDATIONS
# -------------------------------------------------
st.subheader("Countries Recommended Under Your Budget")

user_budget = st.slider(
    "Select Your Annual Budget (USD)",
    5000, 60000, 25000, 1000
)

st.dataframe(
    countries_df[
        countries_df["total_cost_usd"] <= user_budget
    ].sort_values("affordability_score", ascending=False),
    use_container_width=True,
)

# -------------------------------------------------
# UNIVERSITY RECOMMENDATIONS
# -------------------------------------------------
st.subheader("University Recommendations by Country")

selected_country = st.selectbox(
    "Choose a Country",
    sorted(countries_df["country"].unique())
)

matched_universities = universities_df[
    universities_df["country"] == selected_country
].sort_values(["tuition_usd", "world_ranking"])

st.dataframe(
    matched_universities,
    use_container_width=True,
)

# -------------------------------------------------
# TOP UNIVERSITIES (LOW COST + GOOD RANK)
# -------------------------------------------------
st.subheader("Top Universities (Low Tuition & Strong Ranking)")

st.dataframe(
    universities_df.sort_values(
        ["tuition_usd", "world_ranking"]
    ).head(10),
    use_container_width=True,
)

# -------------------------------------------------
# PROJECT SUMMARY
# -------------------------------------------------
st.subheader("Project Summary")

st.write(
    "This project applies data analytics techniques to evaluate foreign study "
    "affordability. It includes feature engineering, ranking logic, budget-based "
    "filtering, and interactive visualizations to support informed decision-making."
)

st.markdown("---")
st.caption(
    "Foreign Study Cost & Affordability Analytics | Data Science & Data Analytics Project"
)
