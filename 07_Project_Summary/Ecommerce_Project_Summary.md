# E-Commerce Sales & Customer Analytics

## 1. Project Overview

This project converts a 100,000-row synthetic e-commerce dataset into a multi-tool analytics deliverable using SQL, Python, and Microsoft Power BI.

The workbook was kept as an untouched raw source, then loaded into a cleaned analytical CSV for validation and reporting. The analysis covers:

- Total sales represented by `TotalAmount`
- Geographic, category, product, device, and referral-source distributions
- Purchase-date trends
- Customer age and gender distributions
- Review-score and session-duration summaries
- Discount-field consistency
- Data-quality validation

### Objectives

1. Establish the actual structure and quality of the dataset.
2. Validate the available sales amount and identify inconsistent source fields.
3. Build reproducible SQL and Python analyses.
4. Create a three-page Power BI dashboard with verified KPIs and charts.
5. Clearly distinguish valid findings from unsupported or unreliable measures.

The project does **not** claim profit or margin because the source has no cost or profit field. It also does not claim repeat-customer behavior because all 100,000 `UserID` values are unique. Discount-impact conclusions are excluded because the discount flag and `TotalAmount` are not reliably related.

## 2. Dataset and Actual Columns

### Source

- Raw Excel workbook: [`01_Raw_Data/Ecommerce_Dataset_Analytics.xlsx`](../01_Raw_Data/Ecommerce_Dataset_Analytics.xlsx)
- Workbook sheet used for analysis: `ecommerce_synthetic_dataset`
- Workbook also contains an empty `Sheet1`
- Raw dataset: 100,000 rows and 21 original fields

### Original data columns

| Column | Description |
|---|---|
| `UserID` | Unique identifier for each synthetic customer record |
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

The dataset is synthetic and is structured as one purchase/customer record per row. It is not a complete order-transactions system: it has no order ID, cost, profit, delivery, region, city, or shipping fields.

### Cleaned analytical CSV

[`02_Cleaned_Data/ecommerce_cleaned.csv`](../02_Cleaned_Data/ecommerce_cleaned.csv) contains the 21 original columns plus 12 validation flags, for 33 columns.

The 12 validation columns are:

- `SalesAmountValidated`
- `DiscountConsistencyValidated`
- `ReviewScoreValid`
- `SignUpDateBeforePurchase`
- `PurchaseDateBeforeLastLogin`
- `AgeValid`
- `PriceValid`
- `QuantityValid`
- `TotalAmountValid`
- `DiscountRateValid`
- `SessionDurationValid`
- `DatesValid`

## 3. Data Cleaning and Validation

The raw Excel file was not modified. The cleaned CSV preserves the source values and adds validation flags.

### Basic quality checks

- 100,000 rows
- 33 columns in the cleaned CSV
- No missing values
- No fully duplicated rows
- 100,000 unique `UserID` values
- 8,999 unique `ProductID` values
- 100,000 purchase/customer records

### Sales validation

`TotalAmount` was compared with `Price * Quantity`.

- Comparable rows: 100,000
- Formula mismatches: 0
- Sales amount was therefore accepted as the available sales measure.

### Numeric and date validation

- `Age`, `Price`, `Quantity`, `TotalAmount`, `DiscountRate`, `ReviewScore`, and `SessionDuration` contain no missing or non-numeric values.
- `SignUpDate` range: 2020-01-01 to 2022-12-31
- `PurchaseDate` range: 2021-01-01 to 2022-01-01
- `LastLogin` range: 2023-11-10 to 2024-11-08
- `PriceValid`, `QuantityValid`, `TotalAmountValid`, `DiscountRateValid`, `SessionDurationValid`, `AgeValid`, and `DatesValid` are true for all 100,000 rows.
- 50,188 rows pass `SignUpDateBeforePurchase`; 49,812 have signup dates after purchase and are flagged.
- `PurchaseDateBeforeLastLogin` is true for all rows.

### Discount validation

`HasDiscountApplied` was compared with whether `DiscountRate` is nonzero.

- 50,264 discount inconsistencies were identified.
- 50,264 rows are flagged by `DiscountConsistencyValidated = FALSE`.
- The flag is aligned with the recomputed comparison.
- No discount values or sales values were altered.

This is a field-consistency issue, not evidence that a discount changed sales.

### Review-score validation

The source review scale was checked against the 1-to-5 boundary.

- Minimum source score: -0.6
- Maximum source score: 8.6
- 85,102 scores within 1-to-5
- 14,898 scores outside 1-to-5
- Average source review score: 4.006239
- Average valid review score: 3.739813

The invalid scores remain in the cleaned CSV and are identified through `ReviewScoreValid`.

## 4. SQL Analysis

[`03_SQL/ecommerce_analysis.sql`](../03_SQL/ecommerce_analysis.sql) is a MySQL 8 script containing SELECT-only checks and aggregations. It does not create or modify database objects.

The script covers:

1. Record count
2. Total sales
3. Total quantity
4. Average sales amount per record
5. Country sales and quantity
6. Category sales and quantity
7. Top 10 products
8. Calendar-month sales
9. Age and gender customer summaries
10. Device-type summaries
11. Referral-source summaries
12. Discount consistency
13. Review-score validity
14. Overall discount and review quality counts

Key SQL design decisions:

- `SUM(TotalAmount)` is used for sales.
- `COUNT(DISTINCT UserID)` is used for unique record/customer counts.
- `DISTINCTCOUNT(UserID)` does not imply repeat behavior because each customer ID occurs once.
- Average sales is described as average sales amount per record, not average order value.
- Discount-impact, profit, RFM, repeat-customer, and delivery analyses are excluded because the required fields or grain are unavailable.

## 5. Python EDA

[`04_Python/ecommerce_eda.py`](../04_Python/ecommerce_eda.py) loads the cleaned CSV, does not overwrite it, validates the 33 expected columns, and writes charts to [`04_Python/charts/`](../04_Python/charts/).

### Libraries used

- **Pandas:** CSV loading, column/type inspection, missing-value and duplicate checks, grouping, and descriptive summaries
- **NumPy:** array-based descriptive statistics and `np.isclose` sales-formula validation
- **Matplotlib:** bar charts, histogram, and line-chart generation

### Verified descriptive results

| Measure | Verified result |
|---|---|
| Full-dataset total sales | 126,085,235.97 |
| 2021 sales | 125,767,967.69 |
| 2022 January partial-month sales | 317,268.28 |
| Total quantity | 249,569 |
| Average sales amount per record | 1,260.8523597 |
| Mean age | 43.46081 |
| Median age | 43 |
| Mean session duration | 62.408836 |

### Country findings

| Country | Total sales |
|---|---:|
| Canada | 21,173,595.80 |
| USA | 21,159,329.31 |
| UK | 21,133,151.41 |
| Australia | 20,945,705.99 |
| India | 20,859,712.74 |
| Germany | 20,813,740.72 |

Country totals are close, with Canada highest and Germany lowest.

### Category findings

| Category | Total sales |
|---|---:|
| Accessories | 31,563,959.61 |
| Books | 31,530,068.10 |
| Apparel | 31,513,438.23 |
| Electronics | 31,477,770.03 |

The category totals are closely grouped.

### Device and referral findings

Device sales:

- Mobile: 42,463,476.54
- Tablet: 42,169,838.00
- Desktop: 41,451,921.43

Referral-source sales:

- Ad Campaign: 31,753,428.05
- Email Marketing: 31,681,040.72
- Organic Search: 31,454,335.05
- Social Media: 31,196,432.15

## 6. Generated Python Charts

### Sales by Country

![Sales by Country](../04_Python/charts/sales_by_country.png)

### Sales by Category

![Sales by Category](../04_Python/charts/sales_by_category.png)

### Monthly Sales Trend

![Monthly Sales Trend](../04_Python/charts/monthly_sales_trend.png)

The monthly series ranges from 2021-01 through 2022-01. January 2022 contains only 267 records and 317,268.28 in sales, so it is a partial-month period rather than a complete monthly comparison.

### Customer Age Distribution by Gender

![Customer Age by Gender](../04_Python/charts/customer_age_by_gender.png)

The observed age range is 18 to 69. Gender totals are 33,193 Female, 33,269 Male, and 33,538 Non-Binary.

### Sales by Device Type

![Sales by Device Type](../04_Python/charts/sales_by_device_type.png)

### Sales by Referral Source

![Sales by Referral Source](../04_Python/charts/sales_by_referral_source.png)

### Discount Field Consistency

![Discount Data Quality](../04_Python/charts/discount_data_quality.png)

### Review-Score Distribution and Validation Range

![Review Score Quality](../04_Python/charts/review_score_quality.png)

## 7. Power BI Dashboard

The interactive report is [`05_PowerBI/Ecommerce_Sales_Customer_Analytics.pbix`](../05_PowerBI/Ecommerce_Sales_Customer_Analytics.pbix). A read-only snapshot is [`06_Dashboard_Export/Ecommerce_Dashboard.pdf`](../06_Dashboard_Export/Ecommerce_Dashboard.pdf).

The report contains three 1920 x 1080 pages:

### Page 1 — Executive Sales Overview

The page displays:

- Total Sales
- Units Sold
- Purchase Records
- Unique Customers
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
- Purchase Date, Country, and Category slicers

The page includes the note that sales represent `Total Amount`, not profit, and that January 2022 is partial-month data.

The PDF snapshot reports 125.77M for the selected 2021 period, 249K units, 100K purchase records, and 100K unique users. The full cleaned CSV reports 126.085M across all 2021-2022-01 values.

### Page 2 — Customer & Engagement Analysis

The page displays:

- Customer age and gender distributions
- Customers by country
- Total sales by device type
- Customer counts by referral source
- Average session duration by device
- Average session duration by age
- Total Customers KPI
- Average Session Duration KPI
- Gender, Country, Device Type, and Referral Source slicers

The page states that customer engagement metrics are descriptive and that each `UserID` appears once in the dataset.

### Page 3 — Product & Discount Analysis

The page displays:

- Distinct Products KPI
- Discount Inconsistency Records KPI
- Invalid Review Score Records KPI
- Sales by Product Name
- Average Valid Review Score by Category
- Discount Data Quality
- Valid Review Score distribution
- Category, Product Name, Discount Applied, and Review Score Valid slicers

The page states that discount consistency and review-score flags identify records with data-quality issues. It also states that sales use `TotalAmount` and do not account for discounts.

Product-name sales in the cleaned data range from 17.829M for Shoes to 18.181M for Book.

## 8. Actual DAX Measures

The measures below were extracted from the embedded model in the `.pbix` file.

```DAX
Total Sales =
SUM(ecommerce_cleaned[TotalAmount])
```

```DAX
Units Sold =
SUM(ecommerce_cleaned[Quantity])
```

```DAX
Purchase Records =
COUNTROWS(ecommerce_cleaned)
```

```DAX
Unique UserIDs =
DISTINCTCOUNT(ecommerce_cleaned[UserID])
```

```DAX
Average Sales per Record =
DIVIDE([Total Sales], [Purchase Records])
```

```DAX
Distinct Products =
DISTINCTCOUNT(ecommerce_cleaned[ProductID])
```

```DAX
Discount Inconsistency Records =
CALCULATE(
    COUNTROWS(ecommerce_cleaned),
    ecommerce_cleaned[DiscountConsistencyValidated] = FALSE()
)
```

```DAX
Invalid Review Score Records =
CALCULATE(
    COUNTROWS(ecommerce_cleaned),
    ecommerce_cleaned[ReviewScoreValid] = FALSE()
)
```

```DAX
Average Valid Review Score =
CALCULATE(
    AVERAGE(ecommerce_cleaned[ReviewScore]),
    ecommerce_cleaned[ReviewScoreValid] = TRUE()
)
```

## 9. Key Findings

1. The full cleaned dataset contains 100,000 records and 126,085,235.97 in validated sales amount.
2. `TotalAmount` exactly matches `Price * Quantity` across all comparable rows.
3. Country sales are evenly distributed: Canada is highest at 21.1736M and Germany is lowest at 20.8137M.
4. Category sales are also closely distributed, with a maximum category difference of approximately 86,000.
5. 2021 monthly sales range from 9.586M in February to 10.833M in January.
6. January 2022 contains only 267 records and is not comparable with the complete 2021 monthly periods.
7. Mobile is the highest-sales device category at 42.4635M, while Desktop is lowest at 41.4519M.
8. Ad Campaign is the highest-sales referral source at 31.7534M; Social Media is lowest at 31.1964M.
9. The age range is 18 to 69, with mean age 43.46.
10. 50,264 records have inconsistent discount fields and 14,898 records have invalid review scores.
11. The average review score for records that pass the 1-to-5 validation is 3.739813.

## 10. Data Quality Limitations

- The data is synthetic and not from a real company.
- The grain is one purchase/customer record per row, not separate order lines or delivery records.
- Every `UserID` is unique, so repeat-customer, loyalty, and frequency analyses are not supported.
- No cost or profit column exists, so profit, margin, and profit trend claims cannot be made.
- No order identifier exists, so an order count or average order value cannot be calculated. `Purchase Records` and average sales per record are used instead.
- The discount flag and discount rate do not consistently align with `TotalAmount`; discount impact cannot be inferred.
- 14,898 review scores fall outside 1-to-5 and should not be included in a valid review-score average.
- 49,812 rows have signup dates later than purchase dates, although this rule may reflect synthetic-date generation rather than a real transaction issue.
- The source has no city or region field, only `Country`.
- There is no delivery date or delivery status, so delivery-duration and on-time analysis is unavailable.
- The 2022-01 period is partial and should not be used as a complete monthly comparison.
- Country, category, device, and referral findings describe the synthetic snapshot and should not be generalized to real business performance.

## 11. Project Conclusion

This project establishes a complete, reproducible analytics workflow around the available data. It uses a retained raw workbook, a cleaned and validated CSV, MySQL 8 SQL analysis, Python/Pandas/NumPy/Matplotlib EDA, and a three-page Power BI report.

The central findings are that the dataset is complete in row structure and sales arithmetic, but contains meaningful field-quality problems in discount consistency and review-score validity. `TotalAmount` is reliable for sales aggregation, and the 100,000 unique IDs should be treated as unique customer records rather than evidence of repeat behavior.

The resulting dashboard provides a clear executive sales view, a demographic and engagement view, and a product and data-quality view. Unsupported analyses are intentionally omitted, making the conclusions consistent with the actual source fields.
