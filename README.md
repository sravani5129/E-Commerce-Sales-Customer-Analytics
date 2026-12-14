# E-Commerce Sales & Customer Analytics

## Project Overview

This project analyzes a synthetic e-commerce dataset containing 100,000 purchase/customer records using SQL, Python, NumPy, Pandas, Matplotlib, and Microsoft Power BI Desktop.

The objective is to understand sales performance, product trends, customer demographics, engagement patterns, and data quality through SQL analysis, Python EDA, and interactive Power BI dashboards.

## Project Objectives

- Analyze overall sales and quantity.
- Identify top-performing products and categories.
- Analyze sales across countries.
- Understand customer age and gender distributions.
- Analyze device types and referral sources.
- Examine customer session duration.
- Evaluate discount consistency and review-score quality.
- Build interactive Power BI dashboards.

## Dataset Overview

- Total records: 100,000
- Original columns: 21
- Additional validation columns: 12
- Total cleaned columns: 33
- Unique UserIDs: 100,000
- Distinct ProductIDs: 8,999

The dataset includes customer details, product information, purchase dates, prices, quantities, sales amounts, discount information, review scores, session duration, device types, and referral sources.

**Data source:** `01_Raw_Data/Ecommerce_Dataset_Analytics.xlsx`

**Cleaned dataset:** `02_Cleaned_Data/ecommerce_cleaned.csv`

## Tools & Technologies

| Tool | Purpose |
|---|---|
| MySQL | SQL querying and analysis |
| Python | Exploratory data analysis |
| NumPy | Numerical operations |
| Pandas | Data manipulation |
| Matplotlib | Data visualization |
| Power BI Desktop | Interactive dashboards |

## Project Workflow

1. Dataset inspection
2. Data cleaning and validation
3. SQL analysis using MySQL
4. Exploratory Data Analysis using Python
5. Visualization using Matplotlib
6. DAX measure creation
7. Interactive dashboard development using Power BI

## SQL Analysis

Created 14 SELECT queries covering:

- Total purchase records
- Total sales amount
- Total quantity
- Average sales per record
- Sales by country
- Sales by category
- Top 10 products
- Monthly sales trends
- Customer age and gender
- Device type analysis
- Referral-source analysis
- Discount consistency
- Review-score validation
- Overall data-quality checks

SQL script: `03_SQL/ecommerce_analysis.sql`

## Python EDA

Used Pandas, NumPy, and Matplotlib to inspect, validate, analyze, and visualize the dataset.

Generated charts:

1. Sales by Country
2. Sales by Category
3. Monthly Sales Trend
4. Customer Age by Gender
5. Sales by Device Type
6. Sales by Referral Source
7. Discount Data Quality
8. Review Score Quality

Python script: `04_Python/ecommerce_eda.py`

Charts folder: `04_Python/charts/`

## Power BI Dashboards

Created three interactive dashboard pages.

### Page 1 – Executive Sales Overview

- Total Sales
- Units Sold
- Purchase Records
- Unique UserIDs
- Average Sales per Record
- Distinct Products
- Discount Inconsistency Records
- Invalid Review Score Records
- Average Valid Review Score
- Monthly Sales Trend
- Sales by Category
- Sales by Country
- Sales by Device Type
- Sales by Referral Source

Slicers: Purchase Date, Country, Category.

### Page 2 – Customer & Engagement Analysis

- Customer Records by Age and Gender
- Customer Records by Country
- Sales by Device Type
- Customer Records by Referral Source
- Average Session Duration by Device Type
- Average Session Duration by Age
- Customer Distribution by Gender
- Total Customers KPI
- Average Session Duration KPI

Slicers: Gender, Country, Device Type, Referral Source.

### Page 3 – Product & Discount Analysis

- Top 10 Products by Sales
- Sales by Category
- Discount Data Quality
- Review Score Distribution
- Average Valid Review Score by Category
- Distinct Products KPI
- Discount Inconsistency Records KPI
- Invalid Review Score Records KPI

Slicers: Category, Product Name, Discount Applied, Review Score Validity.

## Key Findings

| Metric | Result |
|---|---:|
| Total Sales Amount | 126,085,235.97 |
| Total Quantity | 249,569 |
| Purchase Records | 100,000 |
| Unique UserIDs | 100,000 |
| Distinct Products | 8,999 |
| Discount Inconsistency Records | 50,264 |
| Invalid Review Score Records | 14,898 |
| Average Valid Review Score | 3.7398 |

## Data Quality Limitations

- The dataset is synthetic.
- Every UserID occurs only once, so repeat-customer analysis is not supported.
- No cost or profit column is available.
- Discount fields do not consistently align with TotalAmount.
- 14,898 review scores fall outside the valid 1–5 range.
- January 2022 contains only one day of purchase data.
- TotalAmount represents Price × Quantity and does not account for discounts.

Therefore, this project focuses on descriptive sales analysis and data quality rather than profit, repeat-customer behavior, or discount impact.

## Project Folder Structure

```text
Ecommerce_Sales_Customer_Analytics/
│
├── 01_Raw_Data/
│   └── Ecommerce_Dataset_Analytics.xlsx
│
├── 02_Cleaned_Data/
│   └── ecommerce_cleaned.csv
│
├── 03_SQL/
│   └── ecommerce_analysis.sql
│
├── 04_Python/
│   ├── ecommerce_eda.py
│   └── charts/
│
├── 05_PowerBI/
│   └── Ecommerce_Sales_Customer_Analytics.pbix
│
├── 06_Dashboard_Export/
│   └── Ecommerce_Dashboard.pdf
│
├── 07_Project_Summary/
│   └── Ecommerce_Project_Summary.md
│
└── README.md
```

## Conclusion

This project demonstrates an end-to-end data analytics workflow using SQL, Python, and Power BI.

It provides insights into e-commerce sales, product performance, customer demographics, engagement, and data quality through analytical queries, visualizations, and interactive dashboards.

## Power BI Dashboard Screenshots

### Page 1 – Executive Sales Overview

![Executive Sales Overview](page1_executive_sales.png)

### Page 2 – Customer & Engagement Analysis

![Customer & Engagement Analysis](page2_customer_engagement.png)

### Page 3 – Product & Discount Analysis

![Product & Discount Analysis](page3_product_discount.png)