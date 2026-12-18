# E-Commerce Sales & Customer Analytics

## Project Overview

This project analyzes a synthetic e-commerce dataset containing 100,000 purchase/customer records using MySQL, Python, Pandas, NumPy, Matplotlib, Microsoft Power BI, and DAX. The workflow preserves the raw workbook, validates the data, performs SQL and Python analysis, and presents the results in a three-page interactive Power BI report.

Sales are measured using `TotalAmount`, not profit. The source does not include cost or profit fields.

## Project Objectives

- Analyze sales, units sold, and average sales per record.
- Explore sales by product, category, country, device, and referral source.
- Describe customer demographics and session duration.
- Identify discount-field inconsistencies and invalid review scores.
- Build an interactive dashboard and document data limitations.

## Dataset Overview

- 100,000 purchase/customer records
- 21 original columns and 12 validation flags in the 33-column cleaned dataset
- 100,000 unique UserIDs
- 8,999 distinct ProductIDs (displayed as 9K in the dashboard)
- Raw workbook: `01_Raw_Data/Ecommerce_Dataset_Analytics.xlsx`
- Cleaned dataset: `02_Cleaned_Data/ecommerce_cleaned.csv`

The dataset is synthetic and has one purchase/customer record per row. It does not contain an order ID, cost, profit, or shipping/delivery fields.

## Tools & Technologies

| Tool | Purpose |
|---|---|
| MySQL 8 | SQL analysis |
| Python | Exploratory data analysis |
| Pandas | Data loading and manipulation |
| NumPy | Numerical operations and validation |
| Matplotlib | EDA charts |
| Microsoft Power BI Desktop | Interactive dashboard |
| DAX | Dashboard measures |

## Project Workflow

1. Inspect the raw Excel workbook and dataset structure.
2. Preserve the source and use the cleaned CSV with validation flags.
3. Validate sales arithmetic, dates, numeric fields, discount consistency, and review scores.
4. Analyze records and segments with MySQL queries.
5. Perform Python EDA and generate charts with Pandas, NumPy, and Matplotlib.
6. Create DAX measures and build the three-page Power BI report.
7. Interpret findings with the dataset's limitations in mind.

## SQL Analysis

The MySQL 8 script contains 14 `SELECT` queries covering record counts, sales and quantity, average sales per record, country and category comparisons, top products, monthly trends, customer demographics, device and referral-source summaries, and data-quality checks.

SQL script: [`03_SQL/ecommerce_analysis.sql`](03_SQL/ecommerce_analysis.sql)

## Python Exploratory Data Analysis

The Python script checks the cleaned CSV structure, missing and duplicate values, dates, numeric fields, validation flags, descriptive statistics, and the `Price * Quantity` sales formula. It generates charts for:

1. Sales by Country
2. Sales by Category
3. Monthly Sales Trend
4. Customer Age by Gender
5. Sales by Device Type
6. Sales by Referral Source
7. Discount Data Quality
8. Review Score Quality

Python script: [`04_Python/ecommerce_eda.py`](04_Python/ecommerce_eda.py)

Charts: [`04_Python/charts/`](04_Python/charts/)

## Power BI Dashboard

Dashboard: [`05_PowerBI/E-Commerce_Sales_Customer_Analytics.pbix`](05_PowerBI/E-Commerce_Sales_Customer_Analytics.pbix)

PDF export: [`06_Dashboard_Export/E-Commerce Dashboard.pdf`](06_Dashboard_Export/E-Commerce%20Dashboard.pdf)

### Verified dashboard KPIs

| KPI | Displayed value |
|---|---:|
| Total Sales | 126.09M |
| Units Sold | 250K |
| Purchase Records | 100K |
| Unique UserIDs | 100K |
| Average Sales per Record | 1.26K |
| Distinct Products | 9K |
| Discount Inconsistency Records | 50K |
| Invalid Review Score Records | 15K |
| Average Valid Review Score | 3.74 |
| Average Session Duration | 62.41 |

### Page 1 — Executive Sales Overview

**KPIs:** Total Sales, Units Sold, Purchase Records, Unique UserIDs, Average Sales per Record, Distinct Products, Discount Inconsistency Records, Invalid Review Score Records, and Average Valid Review Score.

**Visuals:** Monthly Sales Trend, Sales by Country, Sales by Category, Sales by Device Type, and Sales by Referral Source.

**Slicers:** Purchase Date, Country, and Category.

### Page 2 — Customer & Engagement Analysis

**KPIs:** Total Customers and Average Session Duration.

**Visuals:** Customers by Age & Gender, Customers by Country, Review Score Distribution, Customers by Referral Source, Average Session Duration by Device, and Average Session Duration by Age.

**Slicers:** Gender, Country, Device Type, and Referral Source.

### Page 3 — Product & Discount Analysis

**KPIs:** Distinct Products, Discount Inconsistency Records, and Invalid Review Score Records.

**Visuals:** Sales by Product Name, Average Valid Review Score by Category, Discount Data Quality, and Valid Review Score Distribution.

**Slicers:** Category, Product Name, Discount Applied, and Review Score Valid.

## Key Findings

- Full-dataset sales are 126.09M across 100K purchase records; units sold are 250K.
- Every UserID is unique, so repeat-customer and retention analyses are unsupported.
- The dashboard identifies 50K discount-inconsistency records and 15K invalid review-score records.
- Average valid review score is 3.74, and average session duration is 62.41.
- January 2022 is a partial month, so it should not be compared with full months.

## Data Quality Limitations

- The dataset is synthetic and contains one customer/purchase record per row.
- `TotalAmount` represents sales, not profit; the dataset has no cost or profit field.
- All 100,000 UserIDs are unique, so repeat-customer behavior cannot be assessed.
- Discount flags and rates are inconsistent; discount impact cannot be determined.
- Review scores outside the valid 1–5 range are flagged.
- January 2022 contains only partial-month data.

## Project Folder Structure

```text
Ecommerce_Sales_Customer_Analytics/
├── Ecommerce_Dataset_Analytics.xlsx
├── E_Commerce_Sales_Customer_Analytics_Project_Guide (1).pdf
├── page1_executive_sales.png
├── page2_customer_engagement.png
├── page3_product_discount.png
├── 01_Raw_Data/
│   └── Ecommerce_Dataset_Analytics.xlsx
├── 02_Cleaned_Data/
│   └── ecommerce_cleaned.csv
├── 03_SQL/
│   └── ecommerce_analysis.sql
├── 04_Python/
│   ├── ecommerce_eda.py
│   └── charts/
├── 05_PowerBI/
│   └── E-Commerce_Sales_Customer_Analytics.pbix
├── 06_Dashboard_Export/
│   └── E-Commerce Dashboard.pdf
├── 07_Project_Summary/
│   └── Ecommerce_Project_Summary.md
└── README.md
```

## Conclusion

This project demonstrates an end-to-end analytics workflow using MySQL, Python, Pandas, NumPy, Matplotlib, Power BI, and DAX. The dashboard summarizes sales, customer engagement, products, and data quality. Findings are descriptive and are qualified by the available data: sales are not profit, repeat-customer analysis is unsupported, discount impact cannot be established, and January 2022 is partial.

## Power BI Dashboard Screenshots

### Page 1 — Executive Sales Overview

![Executive Sales Overview](page1_executive_sales.png)

### Page 2 — Customer & Engagement Analysis

![Customer & Engagement Analysis](page2_customer_engagement.png)

### Page 3 — Product & Discount Analysis

![Product & Discount Analysis](page3_product_discount.png)