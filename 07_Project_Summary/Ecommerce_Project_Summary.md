# E-Commerce Sales & Customer Analytics

## 1. Project Overview

This project analyzes a synthetic e-commerce dataset containing 100,000 purchase/customer records using MySQL, Python, Pandas, NumPy, Matplotlib, Microsoft Power BI, and DAX. It combines data validation, SQL analysis, Python exploratory data analysis (EDA), and an interactive three-page dashboard.

The raw workbook is retained unchanged. The cleaned analytical CSV preserves the source values and adds validation flags. `TotalAmount` is the available sales measure; it represents sales, not profit.

## 2. Project Objectives

- Inspect the dataset structure and assess its quality.
- Validate sales arithmetic and identify inconsistent source fields.
- Analyze sales by time, country, category, product, device, and referral source.
- Describe customer demographics and session duration.
- Build reproducible SQL and Python analyses and an interactive Power BI report.
- Distinguish supported findings from analyses the available data cannot support.

## 3. Dataset Information

### Source and grain

- Raw workbook: [`01_Raw_Data/Ecommerce_Dataset_Analytics.xlsx`](../01_Raw_Data/Ecommerce_Dataset_Analytics.xlsx)
- Worksheet used: `ecommerce_synthetic_dataset`
- Source rows: 100,000, with 21 original fields
- Cleaned data: [`02_Cleaned_Data/ecommerce_cleaned.csv`](../02_Cleaned_Data/ecommerce_cleaned.csv), with 100,000 rows and 33 columns (21 source fields plus 12 validation flags)
- Purchase-date coverage: 2021-01-01 to 2022-01-01

Each row represents one synthetic purchase/customer record. Every `UserID` occurs once. The dataset is not a full order or fulfillment system and contains no order ID, cost, profit, city/region, or shipping/delivery fields.

### Original fields

| Field | Description |
|---|---|
| `UserID` | Unique identifier for a customer record |
| `UserName` | Customer name text |
| `Age` | Customer age |
| `Gender` | Customer gender category |
| `Country` | Customer country |
| `SignUpDate` | Customer signup date |
| `ProductID` | Product identifier |
| `ProductName` | Product name |
| `Category` | Product category |
| `Price` | Recorded unit price |
| `PurchaseDate` | Purchase date |
| `Quantity` | Units recorded for the row |
| `TotalAmount` | Recorded sales amount |
| `HasDiscountApplied` | Source discount-application flag |
| `DiscountRate` | Recorded discount rate |
| `ReviewScore` | Recorded review score |
| `ReviewText` | Review text |
| `LastLogin` | Last-login date and time |
| `SessionDuration` | Session duration |
| `DeviceType` | Device used |
| `ReferralSource` | Referral acquisition source |

### Validation flags

The cleaned CSV adds `SalesAmountValidated`, `DiscountConsistencyValidated`, `ReviewScoreValid`, `SignUpDateBeforePurchase`, `PurchaseDateBeforeLastLogin`, `AgeValid`, `PriceValid`, `QuantityValid`, `TotalAmountValid`, `DiscountRateValid`, `SessionDurationValid`, and `DatesValid`.

## 4. Tools and Technologies

| Tool or technology | Use |
|---|---|
| MySQL 8 | Read-only SQL queries and aggregations |
| Python | Reproducible exploratory analysis |
| Pandas | CSV loading, validation, grouping, and summaries |
| NumPy | Numeric summaries and sales-formula comparison |
| Matplotlib | EDA charts |
| Microsoft Power BI Desktop | Interactive dashboard pages and visuals |
| DAX | KPI and analytical measures |
| Excel | Original workbook data source |

## 5. Project Folder Structure

The structure below reflects the current project files, including the three dashboard screenshots and PDF export.

```text
Ecommerce_Sales_Customer_Analytics/
├── Ecommerce_Dataset_Analytics.xlsx
├── E_Commerce_Sales_Customer_Analytics_Project_Guide (1).pdf
├── README.md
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
│       ├── customer_age_by_gender.png
│       ├── discount_data_quality.png
│       ├── monthly_sales_trend.png
│       ├── review_score_quality.png
│       ├── sales_by_category.png
│       ├── sales_by_country.png
│       ├── sales_by_device_type.png
│       └── sales_by_referral_source.png
├── 05_PowerBI/
│   └── E-Commerce_Sales_Customer_Analytics.pbix
├── 06_Dashboard_Export/
│   └── E-Commerce Dashboard.pdf
└── 07_Project_Summary/
    └── Ecommerce_Project_Summary.md
```

## 6. Data Cleaning and Validation

The raw Excel workbook was not modified. The cleaned CSV retains source values and adds validation flags; questionable values are identified rather than silently altered.

### Structural and sales checks

- The cleaned dataset has 100,000 rows and 33 columns.
- No missing values or fully duplicated rows were found.
- There are 100,000 unique `UserID` values and 8,999 unique `ProductID` values.
- `TotalAmount` was compared with `Price * Quantity` across all 100,000 rows; no formula mismatches were found.
- `TotalAmount` is therefore used as the available sales measure, not as profit.

### Date and field checks

- `SignUpDate`: 2020-01-01 to 2022-12-31.
- `PurchaseDate`: 2021-01-01 to 2022-01-01.
- `LastLogin`: 2023-11-10 to 2024-11-08.
- `PriceValid`, `QuantityValid`, `TotalAmountValid`, `DiscountRateValid`, `SessionDurationValid`, `AgeValid`, and `DatesValid` are true for all records.
- 49,812 rows have a signup date after the purchase date and are flagged; this may reflect synthetic date generation.
- `PurchaseDateBeforeLastLogin` is true for all rows.

### Discount and review-score checks

- The source discount flag was compared with whether `DiscountRate` is nonzero. There are 50,264 inconsistent records (`DiscountConsistencyValidated = FALSE`).
- No discount or sales values were changed; this inconsistency does not establish discount impact.
- Review scores were checked against the valid 1–5 range. Source scores range from -0.6 to 8.6.
- 85,102 scores are valid; 14,898 are outside the 1–5 range and flagged.
- The average source review score is 4.006239; the average valid review score is 3.739813 (displayed as 3.74).

## 7. SQL Analysis

[`03_SQL/ecommerce_analysis.sql`](../03_SQL/ecommerce_analysis.sql) is a MySQL 8 script containing 14 `SELECT` queries. It does not create, change, or delete database objects or data.

The queries cover record counts, total sales and quantity, average sales per record, country and category comparisons, top products, monthly sales, customer age and gender, device and referral-source summaries, discount consistency, review-score validity, and overall data-quality counts.

`SUM(TotalAmount)` is used for sales, and `COUNT(DISTINCT UserID)` counts unique customer records. Average sales is per record, not average order value. Profit, discount impact, repeat-customer, RFM, and delivery analyses are unsupported by the available fields and data grain.

## 8. Python Exploratory Data Analysis

[`04_Python/ecommerce_eda.py`](../04_Python/ecommerce_eda.py) reads the cleaned CSV without modifying it. It validates expected columns, missing and duplicate values, date and numeric fields, validation flags, descriptive statistics, and the `Price * Quantity` sales formula.

The script uses Pandas for loading and analysis, NumPy for numeric summaries and formula comparison, and Matplotlib for charts.

### Generated charts

#### Sales by Country

![Sales by Country](../04_Python/charts/sales_by_country.png)

#### Sales by Category

![Sales by Category](../04_Python/charts/sales_by_category.png)

#### Monthly Sales Trend

![Monthly Sales Trend](../04_Python/charts/monthly_sales_trend.png)

January 2022 contains 267 records and 317,268.28 in sales, so it is a partial month rather than a complete monthly comparison.

#### Customer Age Distribution by Gender

![Customer Age by Gender](../04_Python/charts/customer_age_by_gender.png)

#### Sales by Device Type

![Sales by Device Type](../04_Python/charts/sales_by_device_type.png)

#### Sales by Referral Source

![Sales by Referral Source](../04_Python/charts/sales_by_referral_source.png)

#### Discount Field Consistency

![Discount Data Quality](../04_Python/charts/discount_data_quality.png)

#### Review-Score Distribution and Validation Range

![Review Score Quality](../04_Python/charts/review_score_quality.png)

## 9. Power BI Dashboard Details

The interactive report is [`05_PowerBI/E-Commerce_Sales_Customer_Analytics.pbix`](../05_PowerBI/E-Commerce_Sales_Customer_Analytics.pbix). The PDF export is [`06_Dashboard_Export/E-Commerce Dashboard.pdf`](../06_Dashboard_Export/E-Commerce%20Dashboard.pdf).

### Page 1 — Executive Sales Overview

- **KPIs:** Total Sales, Units Sold, Purchase Records, Unique UserIDs, Average Sales per Record, Distinct Products, Discount Inconsistency Records, Invalid Review Score Records, and Average Valid Review Score.
- **Visuals:** Monthly Sales Trend, Sales by Country, Sales by Category, Sales by Device Type, and Sales by Referral Source.
- **Slicers:** Purchase Date, Country, and Category.
- **Context:** The page clarifies that sales represent `TotalAmount`, not profit, and that January 2022 contains partial-month data.

![Executive Sales Overview](../page1_executive_sales.png)

### Page 2 — Customer & Engagement Analysis

- **KPIs:** Total Customers and Average Session Duration.
- **Visuals:** Customers by Age & Gender, Customers by Country, Review Score Distribution, Customers by Referral Source, Average Session Duration by Device, and Average Session Duration by Age.
- **Slicers:** Gender, Country, Device Type, and Referral Source.
- **Context:** Customer engagement is descriptive; each `UserID` appears once.

![Customer & Engagement Analysis](../page2_customer_engagement.png)

### Page 3 — Product & Discount Analysis

- **KPIs:** Distinct Products, Discount Inconsistency Records, and Invalid Review Score Records.
- **Visuals:** Sales by Product Name, Average Valid Review Score by Category, Discount Data Quality, and Valid Review Score Distribution.
- **Slicers:** Category, Product Name, Discount Applied, and Review Score Valid.
- **Context:** Data-quality flags identify inconsistent or invalid records. Sales use `TotalAmount` and do not account for discounts.

![Product & Discount Analysis](../page3_product_discount.png)

## 10. DAX Measures

```DAX
Total Sales =
SUM(ecommerce_cleaned[TotalAmount])

Units Sold =
SUM(ecommerce_cleaned[Quantity])

Purchase Records =
COUNTROWS(ecommerce_cleaned)

Unique UserIDs =
DISTINCTCOUNT(ecommerce_cleaned[UserID])

Average Sales per Record =
DIVIDE([Total Sales], [Purchase Records])

Distinct Products =
DISTINCTCOUNT(ecommerce_cleaned[ProductID])

Discount Inconsistency Records =
CALCULATE(
    COUNTROWS(ecommerce_cleaned),
    ecommerce_cleaned[DiscountConsistencyValidated] = FALSE()
)

Invalid Review Score Records =
CALCULATE(
    COUNTROWS(ecommerce_cleaned),
    ecommerce_cleaned[ReviewScoreValid] = FALSE()
)

Average Valid Review Score =
CALCULATE(
    AVERAGE(ecommerce_cleaned[ReviewScore]),
    ecommerce_cleaned[ReviewScoreValid] = TRUE()
)
```

## 11. Key Performance Indicators

| KPI | Verified dashboard value |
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

## 12. Key Business Findings

These are descriptive findings from the synthetic dataset, not claims about a real business:

1. **Sales arithmetic:** Full-dataset sales are 126.09M across 100K purchase records, and total quantity is 250K. `TotalAmount` matched `Price * Quantity` in all 100,000 comparable rows.
2. **Partial final month:** January 2022 contains 267 records and 317,268.28 in sales; it is not comparable to a complete month.
3. **Segment distribution:** Sales are closely distributed across countries, categories, device types, and referral sources.
4. **Customer records:** All 100K UserIDs are unique, so the data describes individual records and does not support repeat-customer behavior.
5. **Data quality:** There are 50K discount-inconsistency records and 15K invalid review-score records. The average valid review score is 3.74.
6. **Engagement:** Average session duration is 62.41 in the dataset's recorded duration units.

## 13. Data Quality Issues and Limitations

- The dataset is synthetic and contains one purchase/customer record per row.
- Every `UserID` is unique; repeat-customer, retention, loyalty, and RFM analysis are unsupported.
- `TotalAmount` represents sales, not profit. No cost or profit field is available.
- There is no order ID, so order count and average order value cannot be calculated.
- Discount flags and rates are inconsistent; discount impact cannot be inferred.
- Review scores outside 1–5 are flagged and excluded from the valid-score average.
- 49,812 rows have signup dates after purchase dates; this may reflect synthetic date generation.
- City/region and shipping/delivery fields are not available.
- January 2022 is a partial month.
- Findings describe this synthetic dataset and should not be generalized to real-world business performance.

## 14. Project Workflow

1. Inspect the raw Excel workbook and dataset structure.
2. Retain the raw source and use the cleaned CSV with validation flags.
3. Validate sales arithmetic, dates, numeric fields, discount consistency, and review-score ranges.
4. Run MySQL `SELECT` queries for data checks and descriptive aggregations.
5. Use Python, Pandas, NumPy, and Matplotlib for EDA and chart generation.
6. Define DAX measures and build the three-page Power BI report.
7. Compare report results with full-dataset figures while accounting for slicers.
8. Document supported findings and clearly state limitations.

## 15. Skills Demonstrated

- Data profiling, cleaning, and quality validation
- SQL querying and aggregation in MySQL
- Python EDA with Pandas and NumPy
- Visualization with Matplotlib and Power BI
- DAX measure development
- KPI definition and dashboard design
- Communicating findings with appropriate caveats

## 16. Project Conclusion

This project delivers an end-to-end analytics workflow using MySQL, Python, Pandas, NumPy, Matplotlib, Power BI, and DAX. The three-page dashboard summarizes sales, customer and engagement patterns, and product and data-quality results.

The conclusions remain grounded in the available data: sales represent `TotalAmount`, not profit; each `UserID` is unique, so repeat-customer analysis is unsupported; discount impact cannot be established; and January 2022 is a partial month.