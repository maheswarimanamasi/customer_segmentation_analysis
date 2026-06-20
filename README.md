Customer Segmentation Analysis
______________________________

**Project Overview**


Customer Segmentation Analysis is a Machine Learning project that groups customers into different segments based on their purchasing behavior. The project uses the K-Means Clustering algorithm to identify customer groups and provide business insights for targeted marketing strategies.

**Objective**
_______________

The main objective of this project is to:

- Analyze customer demographic and purchasing data.
- Identify customer segments using clustering techniques.
- Understand customer behavior patterns.
- Provide business recommendations based on customer groups.

**Dataset Information**
__________________________

Dataset: Mall Customers Dataset

##Features:
___________
- CustomerID
- Gender
- Age
- Annual Income (k$)
- Spending Score (1-100)

Total Records: 200

Missing Values: 0

Duplicate Records: 0

Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- Jupyter Notebook
- GitHub

Project Workflow
_________________

1. Data Collection

Loaded customer data from the Mall Customers dataset.

2. Data Cleaning

- Checked missing values
- Checked duplicate records
- Verified data types

3. Exploratory Data Analysis

Performed:

- Age Distribution Analysis
- Gender Distribution Analysis
- Income Distribution Analysis
- Spending Score Analysis
- Correlation Analysis

4. Feature Selection

Selected:

- Annual Income (k$)
- Spending Score (1-100)

for customer clustering.

5. K-Means Clustering

Applied the K-Means Clustering algorithm to divide customers into five different groups.

6. Cluster Visualization

Created scatter plots to visualize customer segments and understand spending behavior.

Generated Visualizations

- Age Distribution
- Gender Distribution
- Income Distribution
- Spending Score Distribution
- Correlation Heatmap
- Elbow Method Graph
- Customer Segmentation Plot

**Key Insights**
________________

1. High-income customers with high spending scores are premium customers.
2. High-income customers with low spending scores can be targeted through promotional campaigns.
3. Low-income customers with high spending scores are potential loyal customers.
4. Different customer groups require different marketing strategies.
5. Customer segmentation helps improve business decision-making.

**Business Recommendations**
_____________________________

- Provide loyalty rewards for premium customers.
- Offer personalized promotions to potential customers.
- Create targeted marketing campaigns for each customer segment.
- Improve customer retention strategies based on segment behavior.

**Project Structure**
____________________
Customer_Segmentation_Analysis/

├── customer_segmentation.ipynb

├── Mall_Customers.csv

├── README.md

├── report.pdf

├── requirements.txt

└── images/

  ├── age_distribution.png

  ├── gender_distribution.png

  ├── income_distribution.png

  ├── spending_score_distribution.png

  ├── correlation_heatmap.png

  ├── elbow_method.png

  └── customer_clusters.png

How to Run
____________

1. Clone the repository.
2. Install required libraries using:

pip install -r requirements.txt

3. Open the Jupyter Notebook.
4. Run all cells.
5. Review generated visualizations and insights.

Conclusion
____________


This project demonstrates how Machine Learning can be used to identify customer segments and generate valuable business insights. Customer segmentation helps organizations improve marketing effectiveness, customer satisfaction, and overall business performance.