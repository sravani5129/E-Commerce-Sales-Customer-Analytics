-- E-Commerce Sales & Customer Analytics
-- SQL dialect: MySQL 8
-- Database and table: ecommerce_analytics.ecommerce_cleaned
--
-- This file contains SELECT statements only. It does not create, change, or
-- delete database objects or data. Run each query in MySQL Workbench after
-- connecting to the server.
--
-- Dataset note: each row is one purchase/customer record, and UserID is
-- unique. There is no order ID, cost/profit field, or delivery information.
-- TotalAmount is the available sales amount and was validated against
-- Price * Quantity in the source dataset.

-- 1. Count all records in the imported table.
-- This checks the number of rows available for analysis.
SELECT COUNT(*) AS total_records
FROM ecommerce_analytics.ecommerce_cleaned;

-- 2. Calculate total sales amount.
-- TotalAmount is used because it is the validated sales field in this dataset.
SELECT ROUND(SUM(TotalAmount), 2) AS total_sales_amount
FROM ecommerce_analytics.ecommerce_cleaned;

-- 3. Calculate the total quantity sold.
-- Quantity is the number of units recorded across all rows.
SELECT SUM(Quantity) AS total_quantity_sold
FROM ecommerce_analytics.ecommerce_cleaned;

-- 4. Calculate the average sales amount per dataset row.
-- Since there is no OrderID, this is not average order value.
SELECT ROUND(AVG(TotalAmount), 2) AS average_sales_amount_per_record
FROM ecommerce_analytics.ecommerce_cleaned;

-- 5. Compare sales and quantity by country.
-- The dataset has Country but does not contain city or region fields.
SELECT
    Country,
    ROUND(SUM(TotalAmount), 2) AS total_sales_amount,
    SUM(Quantity) AS total_quantity_sold,
    COUNT(*) AS record_count
FROM ecommerce_analytics.ecommerce_cleaned
GROUP BY Country
ORDER BY total_sales_amount DESC;

-- 6. Compare sales and quantity by product category.
SELECT
    Category,
    ROUND(SUM(TotalAmount), 2) AS total_sales_amount,
    SUM(Quantity) AS total_quantity_sold,
    COUNT(*) AS record_count
FROM ecommerce_analytics.ecommerce_cleaned
GROUP BY Category
ORDER BY total_sales_amount DESC;

-- 7. List the ten products with the highest recorded sales amount.
-- ProductID is included to distinguish products with similar names.
SELECT
    ProductID,
    ProductName,
    Category,
    ROUND(SUM(TotalAmount), 2) AS total_sales_amount,
    SUM(Quantity) AS total_quantity_sold,
    COUNT(*) AS record_count
FROM ecommerce_analytics.ecommerce_cleaned
GROUP BY ProductID, ProductName, Category
ORDER BY total_sales_amount DESC
LIMIT 10;

-- 8. Show sales and quantity by calendar month.
-- DATE_FORMAT groups PurchaseDate values into year-month periods.
SELECT
    DATE_FORMAT(PurchaseDate, '%Y-%m') AS purchase_month,
    ROUND(SUM(TotalAmount), 2) AS total_sales_amount,
    SUM(Quantity) AS total_quantity_sold,
    COUNT(*) AS record_count
FROM ecommerce_analytics.ecommerce_cleaned
WHERE PurchaseDate IS NOT NULL
GROUP BY DATE_FORMAT(PurchaseDate, '%Y-%m')
ORDER BY purchase_month;

-- 9. Summarize customer records by age and gender.
-- Each row has a unique UserID, so record_count corresponds to unique
-- customers in this dataset; it should not be interpreted as repeat behavior.
SELECT
    Age,
    Gender,
    COUNT(DISTINCT UserID) AS customer_count,
    ROUND(SUM(TotalAmount), 2) AS total_sales_amount,
    ROUND(AVG(TotalAmount), 2) AS average_sales_amount_per_customer_record
FROM ecommerce_analytics.ecommerce_cleaned
GROUP BY Age, Gender
ORDER BY Age, Gender;

-- 10. Summarize customer records and sales by device type.
SELECT
    DeviceType,
    COUNT(DISTINCT UserID) AS customer_count,
    ROUND(SUM(TotalAmount), 2) AS total_sales_amount,
    SUM(Quantity) AS total_quantity_sold
FROM ecommerce_analytics.ecommerce_cleaned
GROUP BY DeviceType
ORDER BY total_sales_amount DESC;

-- 11. Summarize customer records and sales by referral source.
SELECT
    ReferralSource,
    COUNT(DISTINCT UserID) AS customer_count,
    ROUND(SUM(TotalAmount), 2) AS total_sales_amount,
    SUM(Quantity) AS total_quantity_sold
FROM ecommerce_analytics.ecommerce_cleaned
GROUP BY ReferralSource
ORDER BY total_sales_amount DESC;

-- 12. Check discount-flag and discount-rate consistency.
-- DiscountConsistencyValidated is a precomputed flag; this query counts rows
-- marked inconsistent and summarizes them by the source discount flag.
SELECT
    HasDiscountApplied,
    COUNT(*) AS record_count,
    SUM(CASE WHEN DiscountRate > 0 THEN 1 ELSE 0 END) AS nonzero_discount_rate_count,
    SUM(CASE WHEN DiscountConsistencyValidated = 0 THEN 1 ELSE 0 END)
        AS flagged_discount_inconsistency_count,
    ROUND(AVG(DiscountRate), 4) AS average_discount_rate,
    ROUND(SUM(TotalAmount), 2) AS total_sales_amount
FROM ecommerce_analytics.ecommerce_cleaned
GROUP BY HasDiscountApplied
ORDER BY HasDiscountApplied;

-- 13. Review the range and validity of review scores.
-- ReviewScoreValid reflects the project's 1-to-5 validation rule. Invalid
-- source values are counted, not corrected or removed.
SELECT
    ReviewScoreValid,
    COUNT(*) AS record_count,
    MIN(ReviewScore) AS minimum_review_score,
    MAX(ReviewScore) AS maximum_review_score,
    ROUND(AVG(ReviewScore), 2) AS average_review_score
FROM ecommerce_analytics.ecommerce_cleaned
GROUP BY ReviewScoreValid
ORDER BY ReviewScoreValid DESC;

-- 14. Get an overall count of discount and review-score quality flags.
-- The totals help quantify data-quality concerns without changing any rows.
SELECT
    COUNT(*) AS total_records,
    SUM(CASE WHEN DiscountConsistencyValidated = 0 THEN 1 ELSE 0 END)
        AS discount_inconsistency_records,
    SUM(CASE WHEN ReviewScoreValid = 0 THEN 1 ELSE 0 END)
        AS invalid_review_score_records
FROM ecommerce_analytics.ecommerce_cleaned;
