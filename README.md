# 📊 DATAWISE 360
### Business Intelligence, Customer Analytics & Data Trust Platform

**DATAWISE 360** is an end-to-end Business Intelligence and Data Analytics project built using Python, Pandas, Plotly, and Streamlit. It transforms raw e-commerce data into meaningful business insights through interactive dashboards, customer analytics, seller performance analysis, and data quality monitoring.

---

## 🚀 Project Overview

The project analyzes the Brazilian E-Commerce Public Dataset by Olist to understand business performance, customer purchasing behavior, product performance, seller efficiency, payment patterns, and delivery operations.

It also includes a Data Trust module to evaluate data quality and identify potential data issues.

## 🎯 Project Objectives

- Analyze overall business performance and revenue trends.
- Understand customer purchasing behavior and segmentation.
- Identify top-performing products and categories.
- Evaluate seller performance and revenue contribution.
- Analyze payment methods and installment patterns.
- Monitor delivery performance and delays.
- Assess data quality and generate recommendations.

## ✨ Key Features

### 1. Business Intelligence
- Total Revenue and Order KPIs
- Monthly Revenue Trends
- Business Performance Scorecard
- Interactive business analytics

### 2. Customer Intelligence
- Customer Purchase Behavior
- Top 10 Customers by Spending
- RFM-based Customer Segmentation
- Historical Customer Lifetime Value Analysis
- Customer Spending Analysis

### 3. Product Intelligence
- Product Performance Analysis
- Top Categories by Revenue
- Category Performance Comparison
- Product Pricing Analysis

### 4. Seller Intelligence
- Seller Revenue Analysis
- Seller State Performance
- Seller Delivery Analysis
- Seller Order Analysis

### 5. Payment Intelligence
- Payment Method Analysis
- Installment Analysis
- Monthly Payment Trends
- Payment Value Analysis

### 6. Delivery Intelligence
- On-Time and Late Delivery Analysis
- Average Delivery Delay
- State-wise Delivery Performance
- Delivery Recommendations

### 7. Data Trust
- Missing Value Analysis
- Duplicate Record Detection
- Primary and Foreign Key Validation
- Data Quality Score
- Data Quality Recommendations

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming and analysis |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive charts |
| Streamlit | Dashboard development |
| Jupyter Notebook | Exploratory data analysis |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
DATAWISE_360/
│
├── -App/
│   └── app.py
│
├── App/
│   └── data/
│
├── Dataset/
│   └── Olist CSV Files
│
├── Documentation/
│
├── Notebooks/
│   └── 01_Data_Quality_Audit.ipynb
│
├── Reports/
│   └── Generated CSV Reports
│
├── .gitignore
├── LICENSE
└── README.md
```

## 📊 Dataset

**Dataset:** Brazilian E-Commerce Public Dataset by Olist

**Source:** [Kaggle – Brazilian E-Commerce Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

The dataset contains information about:
- Customers
- Orders
- Order Items
- Payments
- Reviews
- Products
- Sellers
- Geolocation
- Product Category Translation

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/janhavi023/DATAWISE-360.git
```

### 2. Navigate to Project Directory

```bash
cd DATAWISE-360
```

### 3. Create Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment (Windows)

```bash
.venv\Scripts\activate
```

### 5. Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn jupyter ipykernel openpyxl streamlit plotly
```

### 6. Run the Streamlit Dashboard

```bash
streamlit run "-App/app.py"
```

## 📈 Business Insights

The platform provides insights into:

- Revenue trends and business performance.
- Customer spending patterns and segments.
- Best-performing products and categories.
- Seller revenue contribution.
- Payment preferences.
- Delivery delays and operational performance.
- Data quality issues affecting business analysis.

## 📌 Important Analytical Notes

- The analysis is based on historical Olist data, primarily from 2016–2018.
- Churn uses a project-defined 180-day inactivity threshold.
- Historical CLV is a spending-based proxy, not a predictive CLV model.
- Review sentiment categories are based on review scores, not NLP analysis.
- The Data Quality Score uses a project-defined scoring methodology.

## 🔮 Future Enhancements

- Predictive customer churn modeling.
- Machine Learning-based sales forecasting.
- NLP-based customer review sentiment analysis.
- AI-powered business recommendations.
- Automated data quality monitoring.

## 👩‍💻 Author

**Janhavi Wankhade**

GitHub: [janhavi023](https://github.com/janhavi023)

Project Repository: [DATAWISE-360](https://github.com/janhavi023/DATAWISE-360)

---

⭐ If you find this project interesting, feel free to explore the repository and share your feedback.

**Built with Python, Pandas, Plotly & Streamlit.**


## Power BI Dashboard

- Built a 4-page interactive Power BI dashboard.
- Analyzed Sales, Customers, Products, Sellers, Payments and Delivery.
- Created interactive charts, KPI cards and business reports.
- Used DAX for business performance analysis.

**Tool:** Power BI Desktop

**Dashboard File:** Power BI/DATAWISE_360_Business_Intelligence_Dashboard.pbix







