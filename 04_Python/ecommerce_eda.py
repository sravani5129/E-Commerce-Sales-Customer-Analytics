"""Explore the cleaned e-commerce dataset and save summary charts.

Run this script from VS Code or a terminal. It reads the CSV without changing
it and writes chart images to the charts folder beside this file.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


# Build paths from this script's location so it can be run from any folder.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = PROJECT_ROOT / "02_Cleaned_Data" / "ecommerce_cleaned.csv"
CHARTS_DIR = Path(__file__).resolve().parent / "charts"

# List the source columns and validation flags expected in this project.
ORIGINAL_COLUMNS = [
    "UserID",
    "UserName",
    "Age",
    "Gender",
    "Country",
    "SignUpDate",
    "ProductID",
    "ProductName",
    "Category",
    "Price",
    "PurchaseDate",
    "Quantity",
    "TotalAmount",
    "HasDiscountApplied",
    "DiscountRate",
    "ReviewScore",
    "ReviewText",
    "LastLogin",
    "SessionDuration",
    "DeviceType",
    "ReferralSource",
]

VALIDATION_FLAGS = [
    "SalesAmountValidated",
    "DiscountConsistencyValidated",
    "ReviewScoreValid",
    "SignUpDateBeforePurchase",
    "PurchaseDateBeforeLastLogin",
    "AgeValid",
    "PriceValid",
    "QuantityValid",
    "TotalAmountValid",
    "DiscountRateValid",
    "SessionDurationValid",
    "DatesValid",
]

DATE_COLUMNS = ["SignUpDate", "PurchaseDate", "LastLogin"]
NUMERIC_COLUMNS = [
    "Age",
    "Price",
    "Quantity",
    "TotalAmount",
    "DiscountRate",
    "ReviewScore",
    "SessionDuration",
]


def parse_boolean_column(series: pd.Series, column_name: str) -> pd.Series:
    """Convert common CSV boolean representations to True/False safely."""
    true_values = {True, 1, "true", "1"}
    false_values = {False, 0, "false", "0"}

    def parse_value(value: object) -> object:
        if pd.isna(value):
            return pd.NA
        if isinstance(value, str):
            value = value.strip().lower()
        if value in true_values:
            return True
        if value in false_values:
            return False
        return pd.NA

    parsed = series.map(parse_value).astype("boolean")
    invalid_count = int(parsed.isna().sum())
    if invalid_count:
        raise ValueError(
            f"{column_name} has {invalid_count} missing or unrecognized "
            "boolean values. Review the source instead of assuming a value."
        )
    return parsed


def save_bar_chart(
    values: pd.Series,
    title: str,
    x_label: str,
    y_label: str,
    file_name: str,
    horizontal: bool = False,
) -> None:
    """Save a labeled bar chart using an already calculated summary series."""
    fig, axis = plt.subplots(figsize=(10, 6))
    if horizontal:
        values.sort_values().plot(kind="barh", ax=axis, color="#4472C4")
    else:
        values.plot(kind="bar", ax=axis, color="#4472C4")
    axis.set_title(title)
    axis.set_xlabel(x_label)
    axis.set_ylabel(y_label)
    axis.grid(axis="x" if horizontal else "y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / file_name, dpi=150, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    """Load, validate, summarize, and chart the cleaned dataset."""
    if not CSV_PATH.is_file():
        raise FileNotFoundError(f"Cleaned dataset was not found: {CSV_PATH}")

    # Create the chart output folder if it does not already exist.
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    # Read the source CSV into memory. This script never writes to this file.
    source_df = pd.read_csv(CSV_PATH)
    print("1. DATASET SIZE")
    print(f"Rows: {source_df.shape[0]:,}")
    print(f"Columns: {source_df.shape[1]:,}")
    print(f"CSV path: {CSV_PATH}")

    # Check that all expected source fields and validation flags are available.
    required_columns = ORIGINAL_COLUMNS + VALIDATION_FLAGS
    missing_columns = [column for column in required_columns if column not in source_df]
    if missing_columns:
        raise ValueError(f"Expected CSV columns are missing: {missing_columns}")

    # Show the types Pandas inferred directly from the CSV.
    print("\n2. CSV COLUMN NAMES AND INFERRED DATA TYPES")
    print(source_df.dtypes.to_string())

    # Count missing values and duplicate rows without removing anything.
    print("\n3. MISSING VALUES AND DUPLICATES")
    missing_by_column = source_df.isna().sum()
    print("Missing values by column:")
    print(missing_by_column.to_string())
    print(f"Rows with at least one missing value: {source_df.isna().any(axis=1).sum():,}")
    print(f"Fully duplicated rows: {source_df.duplicated().sum():,}")
    print(f"Duplicate UserID values: {source_df['UserID'].duplicated().sum():,}")

    # Work with a separate in-memory copy for parsing and calculations.
    # The CSV on disk remains unchanged.
    analysis_df = source_df.copy()

    # Parse dates explicitly so malformed values can be counted and reported.
    print("\n4. DATE VALIDATION")
    parsed_dates = {}
    for column in DATE_COLUMNS:
        parsed_dates[column] = pd.to_datetime(analysis_df[column], errors="coerce")
        unparsed_count = int(parsed_dates[column].isna().sum())
        print(
            f"{column}: {unparsed_count:,} missing or unparseable values; "
            f"range {parsed_dates[column].min()} to {parsed_dates[column].max()}"
        )
    analysis_df["PurchaseDateParsed"] = parsed_dates["PurchaseDate"]
    analysis_df["SignUpDateParsed"] = parsed_dates["SignUpDate"]

    # Parse numeric measures explicitly and report any values that cannot be
    # represented as numbers rather than silently treating them as valid.
    numeric_df = analysis_df[NUMERIC_COLUMNS].apply(pd.to_numeric, errors="coerce")
    print("\n5. NUMERIC DATA QUALITY")
    for column in NUMERIC_COLUMNS:
        invalid_count = int(numeric_df[column].isna().sum())
        print(f"{column}: {invalid_count:,} missing or non-numeric values")
        analysis_df[column] = numeric_df[column]

    # Parse booleans in a controlled way; invalid values stop the script so
    # that an unknown value is never silently treated as True or False.
    for column in ["HasDiscountApplied"] + VALIDATION_FLAGS:
        analysis_df[column] = parse_boolean_column(analysis_df[column], column)

    # Summarize numeric data with Pandas and selected statistics with NumPy.
    print("\n6. DESCRIPTIVE STATISTICS (PANDAS)")
    print(numeric_df.describe().to_string())
    print("\nSelected NumPy statistics:")
    for column in NUMERIC_COLUMNS:
        valid_values = numeric_df[column].dropna().to_numpy(dtype=float)
        if valid_values.size:
            print(
                f"{column}: mean={np.mean(valid_values):.3f}, "
                f"median={np.median(valid_values):.3f}, "
                f"standard deviation={np.std(valid_values):.3f}"
            )
        else:
            print(f"{column}: no numeric values available")

    # Validate that the sales amount matches unit price multiplied by quantity.
    comparable_rows = numeric_df[["Price", "Quantity", "TotalAmount"]].notna().all(axis=1)
    formula_matches = np.isclose(
        numeric_df.loc[comparable_rows, "Price"].to_numpy(dtype=float)
        * numeric_df.loc[comparable_rows, "Quantity"].to_numpy(dtype=float),
        numeric_df.loc[comparable_rows, "TotalAmount"].to_numpy(dtype=float),
        rtol=1e-9,
        atol=1e-9,
    )
    formula_mismatch_count = int((~formula_matches).sum())
    print("\nSales formula validation (Price * Quantity versus TotalAmount):")
    print(f"Comparable rows: {int(comparable_rows.sum()):,}")
    print(f"Formula mismatches: {formula_mismatch_count:,}")

    # Aggregate sales and units by country and save a country sales chart.
    print("\n7. COUNTRY-WISE SALES")
    country_summary = (
        analysis_df.groupby("Country", dropna=False)
        .agg(
            TotalSales=("TotalAmount", "sum"),
            QuantitySold=("Quantity", "sum"),
            RecordCount=("UserID", "size"),
        )
        .sort_values("TotalSales", ascending=False)
    )
    print(country_summary.to_string())
    save_bar_chart(
        country_summary["TotalSales"],
        "Sales by Country",
        "Country",
        "Total sales amount (dataset units)",
        "sales_by_country.png",
    )

    # Aggregate sales and units by product category and save a chart.
    print("\n8. CATEGORY-WISE SALES")
    category_summary = (
        analysis_df.groupby("Category", dropna=False)
        .agg(
            TotalSales=("TotalAmount", "sum"),
            QuantitySold=("Quantity", "sum"),
            RecordCount=("UserID", "size"),
        )
        .sort_values("TotalSales", ascending=False)
    )
    print(category_summary.to_string())
    save_bar_chart(
        category_summary["TotalSales"],
        "Sales by Category",
        "Category",
        "Total sales amount (dataset units)",
        "sales_by_category.png",
    )

    # Group purchase activity by calendar month and chart the monthly trend.
    print("\n9. MONTHLY SALES TRENDS")
    monthly_df = analysis_df.loc[analysis_df["PurchaseDateParsed"].notna()].copy()
    monthly_df["PurchaseMonth"] = (
        monthly_df["PurchaseDateParsed"].dt.to_period("M").astype(str)
    )
    monthly_summary = (
        monthly_df.groupby("PurchaseMonth")
        .agg(
            TotalSales=("TotalAmount", "sum"),
            QuantitySold=("Quantity", "sum"),
            RecordCount=("UserID", "size"),
        )
        .sort_index()
    )
    print(monthly_summary.to_string())
    fig, axis = plt.subplots(figsize=(11, 6))
    axis.plot(
        monthly_summary.index,
        monthly_summary["TotalSales"],
        marker="o",
        color="#4472C4",
    )
    axis.set_title("Monthly Sales Trend")
    axis.set_xlabel("Purchase month (YYYY-MM)")
    axis.set_ylabel("Total sales amount (dataset units)")
    axis.tick_params(axis="x", rotation=45)
    axis.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "monthly_sales_trend.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    # Compare customer counts and sales across age and gender groups.
    print("\n10. CUSTOMER AGE AND GENDER ANALYSIS")
    age_gender_summary = (
        analysis_df.groupby(["Age", "Gender"], dropna=False)
        .agg(
            CustomerCount=("UserID", "nunique"),
            TotalSales=("TotalAmount", "sum"),
            AverageSalesPerRecord=("TotalAmount", "mean"),
        )
        .sort_index()
    )
    print(age_gender_summary.to_string())

    # Plot age distributions by gender. Each row represents one unique
    # UserID in this dataset; this does not represent repeat-purchase behavior.
    fig, axis = plt.subplots(figsize=(10, 6))
    for gender, group in analysis_df.groupby("Gender", dropna=False):
        axis.hist(
            group["Age"].dropna(),
            bins=np.arange(17.5, 71.5, 2),
            alpha=0.5,
            label=str(gender),
        )
    axis.set_title("Customer Age Distribution by Gender")
    axis.set_xlabel("Customer age (years)")
    axis.set_ylabel("Customer count (records)")
    axis.legend(title="Gender")
    axis.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "customer_age_by_gender.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    # Summarize the count, quantity, and sales amount by device type.
    print("\n11. DEVICE TYPE ANALYSIS")
    device_summary = (
        analysis_df.groupby("DeviceType", dropna=False)
        .agg(
            CustomerCount=("UserID", "nunique"),
            TotalSales=("TotalAmount", "sum"),
            QuantitySold=("Quantity", "sum"),
        )
        .sort_values("TotalSales", ascending=False)
    )
    print(device_summary.to_string())
    save_bar_chart(
        device_summary["TotalSales"],
        "Sales by Device Type",
        "Device type",
        "Total sales amount (dataset units)",
        "sales_by_device_type.png",
    )

    # Summarize the count, quantity, and sales amount by referral source.
    print("\n12. REFERRAL SOURCE ANALYSIS")
    referral_summary = (
        analysis_df.groupby("ReferralSource", dropna=False)
        .agg(
            CustomerCount=("UserID", "nunique"),
            TotalSales=("TotalAmount", "sum"),
            QuantitySold=("Quantity", "sum"),
        )
        .sort_values("TotalSales", ascending=False)
    )
    print(referral_summary.to_string())
    save_bar_chart(
        referral_summary["TotalSales"],
        "Sales by Referral Source",
        "Referral source",
        "Total sales amount (dataset units)",
        "sales_by_referral_source.png",
    )

    # Compare discount flags with nonzero discount rates and the supplied
    # consistency validation flag. No discount values are altered.
    print("\n13. DISCOUNT DATA-QUALITY ANALYSIS")
    rate_indicates_discount = analysis_df["DiscountRate"].gt(0)
    flag_matches_rate = analysis_df["HasDiscountApplied"].eq(rate_indicates_discount)
    stored_discount_validity = analysis_df["DiscountConsistencyValidated"]
    print(f"HasDiscountApplied counts:\n{analysis_df['HasDiscountApplied'].value_counts(dropna=False)}")
    print(
        "Rows where HasDiscountApplied disagrees with whether DiscountRate is "
        f"nonzero: {(~flag_matches_rate).sum():,}"
    )
    print(
        "Rows flagged inconsistent by DiscountConsistencyValidated: "
        f"{(~stored_discount_validity).sum():,}"
    )
    print(
        "Rows where the stored discount flag differs from the recomputed "
        f"comparison: {(stored_discount_validity != flag_matches_rate).sum():,}"
    )
    discount_quality = pd.crosstab(
        analysis_df["HasDiscountApplied"],
        stored_discount_validity,
    ).reindex(index=[False, True], columns=[True, False], fill_value=0)
    discount_quality.index = ["Discount flag: False", "Discount flag: True"]
    discount_quality.columns = ["Consistent", "Flagged inconsistent"]
    print("Discount records grouped by source flag and validation status:")
    print(discount_quality.to_string())

    # Chart the discount validation status without implying that discounts
    # changed TotalAmount or caused a sales difference.
    fig, axis = plt.subplots(figsize=(8, 6))
    discount_quality.plot(
        kind="bar",
        ax=axis,
        color=["#70AD47", "#C00000"],
    )
    axis.set_title("Discount Field Consistency")
    axis.set_xlabel("Source discount flag")
    axis.set_ylabel("Record count")
    axis.tick_params(axis="x", rotation=0)
    axis.legend(title="Validation status")
    axis.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "discount_data_quality.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    # Check review scores against the documented 1-to-5 validation range.
    # The original review values are retained, including out-of-range values.
    print("\n14. REVIEW-SCORE DATA-QUALITY ANALYSIS")
    review_score_valid = analysis_df["ReviewScore"].between(1, 5, inclusive="both")
    stored_review_validity = analysis_df["ReviewScoreValid"]
    print(f"Minimum review score: {analysis_df['ReviewScore'].min()}")
    print(f"Maximum review score: {analysis_df['ReviewScore'].max()}")
    print(f"Scores within the 1-to-5 range: {review_score_valid.sum():,}")
    print(f"Scores outside the 1-to-5 range: {(~review_score_valid).sum():,}")
    print(
        "Rows flagged invalid by ReviewScoreValid: "
        f"{(~stored_review_validity).sum():,}"
    )
    print(
        "Rows where the stored review flag differs from the recomputed "
        f"1-to-5 check: {(stored_review_validity != review_score_valid).sum():,}"
    )

    # Plot every observed score so out-of-range observations remain visible.
    fig, axis = plt.subplots(figsize=(10, 6))
    review_scores = analysis_df["ReviewScore"].dropna()
    axis.hist(review_scores, bins=30, color="#70AD47", edgecolor="white")
    axis.axvline(1, color="#C00000", linestyle="--", label="Lower valid boundary: 1")
    axis.axvline(5, color="#C00000", linestyle="--", label="Upper valid boundary: 5")
    axis.set_title("Review Score Distribution and Validation Range")
    axis.set_xlabel("Review score (source scale; valid range checked as 1-5)")
    axis.set_ylabel("Record count")
    axis.legend()
    axis.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "review_score_quality.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    # Report the remaining business-rule flag for context without changing it.
    print("\n15. DATE BUSINESS-RULE FLAGS")
    print(
        "SignUpDate after PurchaseDate: "
        f"{(~analysis_df['SignUpDateBeforePurchase']).sum():,} records"
    )
    print(
        "PurchaseDate after LastLogin: "
        f"{(~analysis_df['PurchaseDateBeforeLastLogin']).sum():,} records"
    )

    # Confirm where the chart files were saved.
    print(f"\nCharts saved to: {CHARTS_DIR}")
    for chart_path in sorted(CHARTS_DIR.glob("*.png")):
        print(f"- {chart_path.name}")


if __name__ == "__main__":
    main()
