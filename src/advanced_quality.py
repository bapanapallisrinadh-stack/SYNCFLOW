
import pandas as pd
from pathlib import Path


def run_advanced_quality_checks(orders, payments, deliveries):

    issues = []

    def add_issue(dataset, column, issue, count):
        if count > 0:
            issues.append({
                "dataset": dataset,
                "column": column,
                "issue": issue,
                "records_affected": int(count)
            })

    # --------------------------------
    # ORDERS DATA QUALITY CHECKS
    # --------------------------------

    add_issue(
        "orders",
        "order_id",
        "Duplicate order IDs",
        orders["order_id"].duplicated().sum()
    )

    add_issue(
        "orders",
        "customer_id",
        "Missing customer IDs",
        orders["customer_id"].isna().sum()
    )

    add_issue(
        "orders",
        "product_id",
        "Missing product IDs",
        orders["product_id"].isna().sum()
    )

    order_dates = pd.to_datetime(
        orders["order_date"],
        errors="coerce"
    )

    add_issue(
        "orders",
        "order_date",
        "Missing or invalid order dates",
        order_dates.isna().sum()
    )

    quantities = pd.to_numeric(
        orders["quantity"],
        errors="coerce"
    )

    add_issue(
        "orders",
        "quantity",
        "Missing or non-positive quantities",
        (quantities.isna() | (quantities <= 0)).sum()
    )

    unit_prices = pd.to_numeric(
        orders["unit_price"],
        errors="coerce"
    )

    add_issue(
        "orders",
        "unit_price",
        "Missing or non-positive unit prices",
        (unit_prices.isna() | (unit_prices <= 0)).sum()
    )

    # --------------------------------
    # PAYMENT DATA QUALITY CHECKS
    # --------------------------------

    add_issue(
        "payments",
        "payment_id",
        "Duplicate payment IDs",
        payments["payment_id"].duplicated().sum()
    )

    payment_amounts = pd.to_numeric(
        payments["payment_amount"],
        errors="coerce"
    )

    add_issue(
        "payments",
        "payment_amount",
        "Missing or non-positive payment amounts",
        (
            payment_amounts.isna()
            | (payment_amounts <= 0)
        ).sum()
    )

    # Check payments without matching orders
    payment_order_check = payments.merge(
        orders[["order_id"]].drop_duplicates(),
        on="order_id",
        how="left",
        indicator=True
    )

    unmatched_payments = (
        payment_order_check["_merge"] == "left_only"
    ).sum()

    add_issue(
        "payments",
        "order_id",
        "Payment order not found",
        unmatched_payments
    )

    # Check payment amount mismatches
    order_amounts = orders[
        ["order_id", "quantity", "unit_price"]
    ].copy()

    order_amounts["expected_amount"] = (
        pd.to_numeric(
            order_amounts["quantity"],
            errors="coerce"
        )
        *
        pd.to_numeric(
            order_amounts["unit_price"],
            errors="coerce"
        )
    )

    payment_comparison = payments[
        ["order_id", "payment_amount"]
    ].copy()

    payment_comparison["payment_amount"] = pd.to_numeric(
        payment_comparison["payment_amount"],
        errors="coerce"
    )

    payment_comparison = payment_comparison.merge(
        order_amounts[["order_id", "expected_amount"]],
        on="order_id",
        how="inner"
    )

    mismatched_payments = (
        payment_comparison["payment_amount"].notna()
        & payment_comparison["expected_amount"].notna()
        & (
            (
                payment_comparison["payment_amount"]
                - payment_comparison["expected_amount"]
            ).abs() > 0.01
        )
    ).sum()

    add_issue(
        "payments",
        "payment_amount",
        "Payment amount does not match order amount",
        mismatched_payments
    )

    # --------------------------------
    # DELIVERY DATA QUALITY CHECKS
    # --------------------------------

    add_issue(
        "deliveries",
        "delivery_id",
        "Duplicate delivery IDs",
        deliveries["delivery_id"].duplicated().sum()
    )

    valid_statuses = [
        "Shipped",
        "Pending",
        "Delivered"
    ]

    delivery_statuses = (
        deliveries["delivery_status"]
        .astype("string")
        .str.strip()
    )

    add_issue(
        "deliveries",
        "delivery_status",
        "Missing or invalid delivery statuses",
        (
            delivery_statuses.isna()
            | ~delivery_statuses.isin(valid_statuses)
        ).sum()
    )

    # Check deliveries without matching orders
    delivery_order_check = deliveries.merge(
        orders[["order_id"]].drop_duplicates(),
        on="order_id",
        how="left",
        indicator=True
    )

    unmatched_deliveries = (
        delivery_order_check["_merge"] == "left_only"
    ).sum()

    add_issue(
        "deliveries",
        "order_id",
        "Delivery order not found",
        unmatched_deliveries
    )

    # --------------------------------
    # FINAL QUALITY REPORT
    # --------------------------------

    report = pd.DataFrame(
        issues,
        columns=[
            "dataset",
            "column",
            "issue",
            "records_affected"
        ]
    )

    return report


# --------------------------------
# STANDALONE EXECUTION
# --------------------------------

if __name__ == "__main__":

    from src.ingestion import load_datasets

    orders, payments, deliveries = load_datasets()

    report = run_advanced_quality_checks(
        orders,
        payments,
        deliveries
    )

    print("\nADVANCED DATA QUALITY REPORT")
    print("=" * 60)

    if report.empty:
        print("No data quality issues detected.")

    else:
        print(report.to_string(index=False))

    output_dir = Path("reports")
    output_dir.mkdir(parents=True, exist_ok=True)

    report.to_csv(
        output_dir / "advanced_quality_report.csv",
        index=False
    )

    print("\nReport saved successfully!")
