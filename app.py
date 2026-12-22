
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration

st.set_page_config(
    page_title="Request Analytics Dashboard",
    layout="wide"
)

# Load dashboard dataset
@st.cache_data
def load_data():
    df = pd.read_csv("data/dashboard_data.csv")
    df["RAISED_ON"] = pd.to_datetime(
    	df["RAISED_ON"], format="mixed",dayfirst=True, errors="coerce"
)
    return df.dropna(subset=["RAISED_ON"])

df = load_data()

# Dashboard title
st.title("Request Analytics Dashboard")
st.caption("April 2026 | Request volume and trends")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

min_date = df["RAISED_ON"].min().date()
max_date = df["RAISED_ON"].max().date()

date_range = st.sidebar.date_input(
    "Select date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

categories = sorted(df["CATEGORY"].dropna().unique())
selected_categories = st.sidebar.multiselect(
    "Select category",
    categories,
    default=categories
)

# Handle missing site values
df["SITE"] = df["SITE"].fillna("Unallocated")

# Create area filter
areas = sorted(df["SITE"].unique())

selected_areas = st.sidebar.multiselect(
    "Select area",
    areas,
    default=areas
)

# Apply filters
filtered_df = df.copy()

if len(date_range) == 2:
    filtered_df = filtered_df[
        filtered_df["RAISED_ON"].dt.date.between(
            date_range[0], date_range[1]
        )
    ]

filtered_df = filtered_df[
    filtered_df["CATEGORY"].isin(selected_categories)
    & filtered_df["SITE"].isin(selected_areas)
]

# Summary metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Requests", len(filtered_df))
col2.metric(
    "Open Requests",
    (filtered_df["STATUS"] == "OPEN").sum()
)
col3.metric(
    "Completed Requests",
    (filtered_df["STATUS"] == "COMPLETED").sum()
)

st.divider()

# Ranked category table
st.subheader("Ranked Requests by Category")

ranked = (
    filtered_df.groupby("CATEGORY")
    .size()
    .reset_index(name="Request Count")
    .sort_values("Request Count", ascending=False)
)

ranked.insert(0, "Rank", range(1, len(ranked) + 1))

st.dataframe(ranked, width="stretch", hide_index=True)

# Daily trend chart
st.subheader("Daily Request Trends")

daily = (
    filtered_df.assign(
        Date=filtered_df["RAISED_ON"].dt.date
    )
    .groupby("Date")
    .size()
    .reset_index(name="Requests")
)

fig = px.line(
    daily,
    x="Date",
    y="Requests",
    markers=True,
    title="Requests Raised Per Day"
)

st.plotly_chart(fig, width="stretch")

st.caption("Filters update the ranked table and daily trend chart.")
