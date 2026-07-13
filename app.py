import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Customer Segmentation Analysis",
    page_icon="📊",
    layout="centered"
)

st.title("📊 Customer Segmentation Analysis")
st.markdown("---")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "Home",
        "Dataset",
        "EDA",
        "Customer Segmentation",
        "Cluster Summary",
        "Business Insights"
    ]
)

# -----------------------------
# Load Dataset
# -----------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("Mall_Customers.csv")
    return df

df = load_data()
if page == "Home":

    st.header("Project Overview")

    st.write("""
This project performs Customer Segmentation using the K-Means Clustering algorithm.

### Objectives
- Analyze customer demographics
- Understand spending behavior
- Segment customers into groups
- Generate business insights
- Recommend marketing strategies
""")

    st.subheader("Dataset Information")

    col1, col2, col3 = st.columns(3)

    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Missing Values", df.isnull().sum().sum())

    st.markdown("---")

    st.subheader("Features")
    for column in df.columns:
        st.markdown(f"{column}")
elif page == "Dataset":

    st.header("📂 Dataset")

    st.subheader("Dataset Preview")
    st.dataframe(df, use_container_width=True)

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Missing Values", df.isnull().sum().sum())

    st.markdown("---")

    st.subheader("Column Names")

    feature_df = pd.DataFrame({
        "Features": df.columns
    })

    st.table(feature_df)

    st.markdown("---")

    st.subheader("Data Types")
    st.dataframe(df.dtypes.astype(str).reset_index().rename(
        columns={"index":"Column",0:"Data Type"}
    ))

    st.markdown("---")

    st.subheader("Statistical Summary")
    st.dataframe(df.describe())

    st.markdown("---")

    st.subheader("Missing Values")

    missing = df.isnull().sum().reset_index()
    missing.columns = ["Column","Missing Values"]

    st.dataframe(missing)

    st.markdown("---")

    st.subheader("Duplicate Records")
    st.success(f"Duplicate Rows : {df.duplicated().sum()}")
elif page == "EDA":

    st.header("📊 Exploratory Data Analysis")

    st.write("Visual analysis of customer demographics and spending behaviour.")

    st.markdown("---")

    st.subheader("Age Distribution")
    st.image("images/age_distribution.png", use_container_width=True)

    st.markdown("---")

    st.subheader("Gender Distribution")
    st.image("images/gender_distribution.png", use_container_width=True)

    st.markdown("---")

    st.subheader("Annual Income Distribution")
    st.image("images/income_distribution.png", use_container_width=True)

    st.markdown("---")

    st.subheader("Spending Score Distribution")
    st.image("images/spending_score_distribution.png", use_container_width=True)

    st.markdown("---")

    st.subheader("Elbow Method")
    st.image("images/elbow_method.png", use_container_width=True)
    st.subheader("Correlation heatmap")
    st.image("images/correlation_heatmap.png", use_container_width=True)

    st.markdown("---")

    st.success("EDA Completed Successfully")
elif page == "Customer Segmentation":
    st.header("🎯 Customer Segmentation")

    from sklearn.cluster import KMeans

    # Use Annual Income and Spending Score
    X = df[['Annual Income (k$)', 'Spending Score (1-100)']]

    kmeans = KMeans(n_clusters=5, random_state=42)
    df['Cluster'] = kmeans.fit_predict(X)

    fig, ax = plt.subplots(figsize=(8,6))

    scatter = ax.scatter(
        df['Annual Income (k$)'],
        df['Spending Score (1-100)'],
        c=df['Cluster'],
        cmap='viridis',
        s=80
    )

    ax.scatter(
        kmeans.cluster_centers_[:,0],
        kmeans.cluster_centers_[:,1],
        s=250,
        c='red',
        marker='X',
        label='Centroids'
    )

    ax.set_xlabel("Annual Income (k$)")
    ax.set_ylabel("Spending Score")
    ax.set_title("Customer Segments")
    ax.legend()

    st.pyplot(fig)
elif page == "Cluster Summary":
    st.header("📋 Cluster Summary")
    X = df[['Annual Income (k$)', 'Spending Score (1-100)']]

    from sklearn.cluster import KMeans

    kmeans = KMeans(n_clusters=5, random_state=42)
    df["Cluster"] = kmeans.fit_predict(X)
    cluster_summary = df.groupby("Cluster").mean(numeric_only=True)

    st.dataframe(cluster_summary)

    st.subheader("Customers in Each Cluster")

    st.bar_chart(df["Cluster"].value_counts().sort_index())
elif page == "Business Insights":
    st.header("💼 Business Insights")

    st.success("Cluster 0: Premium customers with high income and high spending.")

    st.info("Cluster 1: Customers with moderate income and moderate spending.")

    st.warning("Cluster 2: High income customers with low spending. Target them using personalized offers.")

    st.error("Cluster 3: Low income and low spending customers. Focus on budget-friendly products.")

    st.success("Cluster 4: Young customers with high spending. Offer loyalty programs and exclusive discounts.")

    st.markdown("---")

    st.subheader("Marketing Recommendations")

    st.write("""
    ✅ Give loyalty rewards to premium customers.

    ✅ Offer personalized discounts to increase spending.

    ✅ Promote affordable products to budget-conscious customers.

    ✅ Recommend premium products to high-income customers.

    ✅ Use customer segmentation for targeted marketing campaigns.
    """)