# 📊 Customer Segmentation Analysis using K-Means Clustering

## 📌 Project Overview

This project performs **Customer Segmentation** using the **K-Means Clustering** algorithm. It analyzes customer demographics and purchasing behavior to divide customers into meaningful groups that can help businesses create targeted marketing strategies.

The project also includes an interactive **Streamlit Web Application** for exploring the dataset, visualizations, clustering results, and business insights. :contentReference[oaicite:0]{index=0}

---

## 🎯 Objectives

- Analyze customer demographics
- Explore customer spending behavior
- Perform customer segmentation using K-Means Clustering
- Visualize customer groups
- Generate business insights for marketing decisions

---

## 📂 Dataset

**Dataset:** Mall Customers Dataset

Features:

- CustomerID
- Gender
- Age
- Annual Income (k$)
- Spending Score (1–100)

Rows: **200**

Columns: **5**

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit

---

## 📈 Exploratory Data Analysis (EDA)

The project includes the following visualizations:

- Age Distribution
- Gender Distribution
- Annual Income Distribution
- Spending Score Distribution
- Correlation Heatmap
- Elbow Method for Optimal Clusters

---

## 🤖 Machine Learning

Algorithm Used:

- K-Means Clustering

Steps:

1. Load Dataset
2. Data Cleaning
3. Feature Selection
4. Data Scaling
5. Determine Optimal K using Elbow Method
6. Train K-Means Model
7. Predict Customer Clusters
8. Visualize Segments

---

## 🌐 Streamlit Application

The application contains the following pages:

- 🏠 Home
- 📂 Dataset
- 📊 Exploratory Data Analysis
- 🎯 Customer Segmentation
- 📋 Cluster Summary
- 💼 Business Insights

---

## 📁 Project Structure

```
customer_segmentation_analysis/
│
├── app.py
├── customer_segmentation.ipynb
├── Mall_Customers.csv
├── requirements.txt
├── README.md
│
├── images/
│   ├── age_distribution.png
│   ├── gender_distribution.png
│   ├── income_distribution.png
│   ├── spending_score_distribution.png
│   ├── elbow_method.png
│   ├── correlation_heatmap.png
│   └── customer_clusters.png
```

---

## ▶️ How to Run

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/customer_segmentation_analysis.git
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

---

## 📊 Business Insights

- High-income & high-spending customers are premium customers.
- High-income & low-spending customers require targeted promotions.
- Young customers with high spending can be targeted with loyalty programs.
- Low-income customers respond well to discount-based campaigns.

---

## 📷 Screenshots

Include screenshots of:

- Home Page
- Dataset Page
- EDA
- Customer Segmentation
- Cluster Summary
- Business Insights

---

## 👩‍💻 Author

**Maheswari**

B.Tech – Computer Science and Engineering

Python | Data Analytics | Machine Learning

---

## ⭐ Future Improvements

- Deploy on Streamlit Community Cloud
- Add downloadable reports
- Implement DBSCAN and Hierarchical Clustering
- Add interactive Plotly visualizations
- Include customer prediction for new users