import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page configuration
st.set_page_config(
    page_title="Remote Sensing EDA Dashboard",
    page_icon="🌍",
    layout="wide"
)
# Sidebar
st.sidebar.title("Remote Sensing EDA")

st.sidebar.write("### Project Information")

st.sidebar.write("Study Region: California")
st.sidebar.write("Study Period: 2002–2015")
st.sidebar.write("Frequency: Monthly")
st.sidebar.write("Observations: 156")

st.sidebar.divider()

st.sidebar.info(
    "Explore hydroclimatic variables, vegetation "
    "anomalies and their relationships."
)

# Dashboard title
st.title("🌍 Remote Sensing & Hydroclimatic Analysis")
st.write("Exploring relationships between environmental conditions and vegetation anomalies.")
st.markdown("""
### About This Project

This dashboard explores the relationship between hydroclimatic
conditions and vegetation anomalies in the Sacramento and
San Joaquin River basins, California.

**Study Period:** October 2002 – September 2015

**Objective:** Understand how precipitation, water storage,
temperature and evapotranspiration relate to vegetation variability.

**Data Frequency:** Monthly
""")

# Load dataset
df = pd.read_csv("data/Dataset-1.csv")

# Remove completely empty rows and columns
df = df.dropna(axis=1, how="all")
df = df.dropna(axis=0, how="all")

# Convert date column
df["Month"] = pd.to_datetime(
    df["Month"].astype(int).astype(str),
    format="%Y%m"
)

st.success("Dataset loaded successfully!")
# KPI Metrics
st.subheader("Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Records", len(df))

with col2:
    st.metric("Total Variables", len(df.columns) - 1)

with col3:
    st.metric("Start Date", df["Month"].min().strftime("%b %Y"))

with col4:
    st.metric("End Date", df["Month"].max().strftime("%b %Y"))

st.divider()

st.subheader("1. Variable Distribution")

numeric_columns = df.select_dtypes(include="number").columns.tolist()

selected_variable = st.selectbox(
    "Select an environmental variable",
    numeric_columns
)

fig, ax = plt.subplots(figsize=(10, 5))

sns.histplot(
    df[selected_variable],
    bins=20,
    kde=True,
    ax=ax
)

ax.set_title(f"Distribution of {selected_variable}")
ax.set_xlabel(selected_variable)
ax.set_ylabel("Frequency")

st.pyplot(fig)
plt.close(fig)

st.divider()

st.subheader("2. Time-Series Analysis")

time_variable = st.selectbox(
    "Select a variable to analyse over time",
    numeric_columns,
    key="time_variable"
)

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(
    df["Month"],
    df[time_variable],
    marker=".",
    linewidth=1
)

ax.axhline(0, linestyle="--", alpha=0.6)

ax.set_title(f"{time_variable} Over Time")
ax.set_xlabel("Month")
ax.set_ylabel(time_variable)

plt.xticks(rotation=45)
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)

st.divider()

st.subheader("3. Correlation Analysis")

corr = df[numeric_columns].corr()

fig, ax = plt.subplots(figsize=(12, 8))

sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    center=0,
    ax=ax
)

ax.set_title("Correlation Between Environmental Variables")

st.pyplot(fig)
plt.close(fig)

st.divider()

st.subheader("4. Relationship Analysis")

col1, col2 = st.columns(2)

with col1:
    x_variable = st.selectbox(
        "Select X-axis variable",
        numeric_columns,
        index=numeric_columns.index("TWSA\n(mm)")
    )

with col2:
    y_variable = st.selectbox(
        "Select Y-axis variable",
        numeric_columns,
        index=numeric_columns.index("NDVI")
    )

fig, ax = plt.subplots(figsize=(10, 5))

sns.regplot(
    data=df,
    x=x_variable,
    y=y_variable,
    ax=ax,
    scatter_kws={"alpha": 0.6},
    line_kws={"color": "red"}
)

ax.set_title(f"{y_variable} vs {x_variable}")

st.pyplot(fig)
plt.close(fig)

correlation = df[x_variable].corr(df[y_variable])

st.metric("Correlation", f"{correlation:.2f}")

st.divider()

st.subheader("5. Monthly Pattern Analysis")

df["Month_Number"] = df["Month"].dt.month

monthly_avg = df.groupby("Month_Number")[numeric_columns].mean()

monthly_variable = st.selectbox(
    "Select variable for monthly analysis",
    numeric_columns,
    key="monthly_variable"
)

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(
    monthly_avg.index,
    monthly_avg[monthly_variable],
    marker="o"
)

ax.axhline(0, linestyle="--", alpha=0.6)

ax.set_title(f"Average Monthly Pattern - {monthly_variable}")
ax.set_xlabel("Calendar Month")
ax.set_ylabel("Average Anomaly")
ax.set_xticks(range(1, 13))

st.pyplot(fig)
plt.close(fig)

st.divider()

st.subheader("6. Average Anomaly by Variable")

bar_data = df[numeric_columns].mean()

fig, ax = plt.subplots(figsize=(12, 6))

bar_data.plot(kind="bar", ax=ax)

ax.axhline(0, linestyle="--", alpha=0.6)
ax.set_title("Average Anomaly Across Environmental Variables")
ax.set_xlabel("Environmental Variables")
ax.set_ylabel("Mean Anomaly")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
ax.invert_yaxis()

st.pyplot(fig)
plt.close(fig)

st.divider()

st.subheader("7. NDVI Anomaly Categories")

ndvi_category = pd.cut(
    df["NDVI"],
    bins=[-float("inf"), -0.001, 0.001, float("inf")],
    labels=["Negative", "Near Zero", "Positive"]
)

ndvi_counts = ndvi_category.value_counts()

fig, ax = plt.subplots(figsize=(7, 7))

ax.pie(
    ndvi_counts,
    labels=ndvi_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

ax.set_title("Distribution of NDVI Anomaly Categories")

st.pyplot(fig)
plt.close(fig)

st.divider()
st.divider()

st.subheader("Key Findings")

twsa_ndvi = df["TWSA\n(mm)"].corr(df["NDVI"])

precip_ndvi = df["Precipitation\n(mm/month)"].corr(df["NDVI"])

vpd_ndvi = df["Mean Vapor Pressure Deficit (hPa)"].corr(df["NDVI"])
st.write("Calculated correlations:", twsa_ndvi, precip_ndvi, vpd_ndvi)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("TWSA vs NDVI", f"{twsa_ndvi:.2f}")

with col2:
    st.metric("Precipitation vs NDVI", f"{precip_ndvi:.2f}")

with col3:
    st.metric("VPD vs NDVI", f"{vpd_ndvi:.2f}")

st.info(
    "Total water storage anomalies show a stronger positive "
    "association with vegetation greenness anomalies than "
    "precipitation anomalies do in this dataset. "
    "Correlation does not establish causation."
)
st.subheader("6. Dataset Explorer")

st.write("Explore the cleaned dataset.")

st.dataframe(df, use_container_width=True)

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Dataset as CSV",
    data=csv,
    file_name="cleaned_remote_sensing_data.csv",
    mime="text/csv"
)