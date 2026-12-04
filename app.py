
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Bank Customer Churn Analysis",
    page_icon="🏦",
    layout="wide"
)

sns.set_theme(style="whitegrid")

# Title
st.title("🏦 Bank Customer Churn Analysis")
st.subheader("Predictive Modeling and Risk Scoring for Bank Customer Churn")
st.write(
    "An interactive dashboard to explore customer information "
    "and understand the factors associated with bank customer churn."
)

# Load dataset
@st.cache_data
def load_data():
    file_path = Path("European_Bank.csv")

    if not file_path.exists():
        file_path = Path("European_Bank(1).csv")

    if not file_path.exists():
        return None

    df = pd.read_csv(file_path)
    df.columns = df.columns.str.strip()

    return df

df = load_data()

if df is None:
    st.error("Dataset not found. Please check the CSV filename in GitHub.")
    st.stop()

# Check required column
required_columns = ["Exited"]

if not all(col in df.columns for col in required_columns):
    st.error("The dataset must contain an 'Exited' column.")
    st.stop()

df["Exited"] = pd.to_numeric(df["Exited"], errors="coerce")
df = df.dropna(subset=["Exited"])

# Sidebar filters
st.sidebar.header("Dashboard Filters")

filtered_df = df.copy()

if "Geography" in df.columns:
    locations = ["All"] + sorted(df["Geography"].dropna().unique().tolist())
    selected_location = st.sidebar.selectbox("Select Geography", locations)

    if selected_location != "All":
        filtered_df = filtered_df[
            filtered_df["Geography"] == selected_location
        ]

if "Gender" in df.columns:
    genders = ["All"] + sorted(df["Gender"].dropna().unique().tolist())
    selected_gender = st.sidebar.selectbox("Select Gender", genders)

    if selected_gender != "All":
        filtered_df = filtered_df[
            filtered_df["Gender"] == selected_gender
        ]

# Key Performance Indicators
total_customers = len(filtered_df)
churned = int((filtered_df["Exited"] == 1).sum())
retained = int((filtered_df["Exited"] == 0).sum())

churn_rate = (
    (churned / total_customers) * 100
    if total_customers > 0 else 0
)

st.header("Customer Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", f"{total_customers:,}")
col2.metric("Churned Customers", f"{churned:,}")
col3.metric("Retained Customers", f"{retained:,}")
col4.metric("Churn Rate", f"{churn_rate:.2f}%")

st.divider()

# Customer distribution by Geography - PIE CHART
st.header("Customer Distribution by Geography")

if "Geography" in filtered_df.columns:
    geo_counts = filtered_df["Geography"].value_counts()

    if not geo_counts.empty:
        fig, ax = plt.subplots(figsize=(7, 5))
        ax.pie(
            geo_counts.values,
            labels=geo_counts.index,
            autopct="%1.1f%%",
            startangle=90
        )
        ax.set_title("Customer Distribution by Geography")
        ax.axis("equal")
        st.pyplot(fig)
        plt.close(fig)

st.divider()

# Function to display churn rate charts
def show_churn_chart(data, column, title):
    if column not in data.columns:
        return

    chart_data = data[[column, "Exited"]].copy()
    chart_data["Exited"] = pd.to_numeric(
        chart_data["Exited"], errors="coerce"
    )
    chart_data = chart_data.dropna()

    if chart_data.empty:
        return

    result = (
        chart_data.groupby(column, observed=False)["Exited"]
        .mean()
        .mul(100)
        .reset_index()
    )

    result.columns = [column, "Churn Rate"]

    fig, ax = plt.subplots(figsize=(8, 4))

    sns.barplot(
        data=result,
        x=column,
        y="Churn Rate",
        ax=ax
    )

    ax.set_title(title)
    ax.set_ylabel("Churn Rate (%)")
    ax.set_xlabel(column)
    ax.tick_params(axis="x", rotation=30)

    st.pyplot(fig)
    plt.close(fig)

# Age analysis
st.header("Customer Churn Analysis")

if "Age" in filtered_df.columns:
    age_data = filtered_df.copy()
    age_data["Age"] = pd.to_numeric(age_data["Age"], errors="coerce")

    age_data["Age Group"] = pd.cut(
        age_data["Age"],
        bins=[0, 27, 37, 57, 67, 100],
        labels=["18-27", "28-37", "38-57", "58-67", "68-100"]
    )

    show_churn_chart(
        age_data,
        "Age Group",
        "Age Group vs Churn Rate"
    )

# Other analysis charts
chart_columns = {
    "Gender": "Gender vs Churn Rate",
    "Geography": "Geography vs Churn Rate",
    "Tenure": "Tenure vs Churn Rate",
    "NumOfProducts": "Number of Products vs Churn Rate",
    "CreditScore": "Credit Score vs Churn Rate",
    "IsActiveMember": "Active Member vs Churn Rate",
    "Balance": "Balance vs Churn Rate",
    "EstimatedSalary": "Estimated Salary vs Churn Rate"
}

for column, title in chart_columns.items():
    if column == "Geography":
        continue

    if column in filtered_df.columns:
        st.subheader(title)

        # Group continuous numerical values into ranges
        if column in ["CreditScore", "Balance", "EstimatedSalary"]:
            temp = filtered_df.copy()
            temp[column] = pd.to_numeric(
                temp[column], errors="coerce"
            )

            temp["Range"] = pd.cut(
                temp[column],
                bins=5,
                duplicates="drop"
            )

            show_churn_chart(temp, "Range", title)
        else:
            show_churn_chart(filtered_df, column, title)

# Dataset preview
st.divider()
st.header("Dataset Preview")

st.dataframe(filtered_df.head(20), use_container_width=True)

# Dataset information
st.header("Dataset Information")

col1, col2 = st.columns(2)

with col1:
    st.write("**Number of Rows:**", len(filtered_df))
    st.write("**Number of Columns:**", len(filtered_df.columns))

with col2:
    st.write("**Missing Values:**", int(filtered_df.isnull().sum().sum()))
    st.write(
        "**Duplicate Rows:**",
        int(filtered_df.duplicated().sum())
    )

st.caption("Bank Customer Churn Analysis | Project Dashboard")
