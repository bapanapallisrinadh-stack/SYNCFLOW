import pandas as pd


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

    add_issue(
        "orders",
        "order_date",
        "Missing or invalid order dates",
        pd.to_datetime(
            orders["order_date"],
            errors="coerce"
        ).isna().sum()
    )

    add_issue(
        "orders",
        "quantity",
        "Missing or non-positive quantities",
        (
            orders["quantity"].isna()
            | (pd.to_numeric(
                orders["quantity"],
                errors="coerce"
            ) <= 0)
        ).sum()
    )

    add_issue(
        "orders",
        "unit_price",
        "Missing or non-positive unit prices",
        (
            orders["unit_price"].isna()
            | (pd.to_numeric(
                orders["unit_price"],
                errors="coerce"
            ) <= 0)
        ).sum()
    )

    # --------------------------------
    # PAYMENTS DATA QUALITY CHECKS
    # --------------------------------

    add_issue(
        "payments",
        "payment_id",
        "Duplicate payment IDs",
        payments["payment_id"].duplicated().sum()
    )

    add_issue(
        "payments",
        "payment_amount",
        "Missing or non-positive payment amounts",
        (
            payments["payment_amount"].isna()
            | (pd.to_numeric(
                payments["payment_amount"],
                errors="coerce"
            ) <= 0)
        ).sum()
    )

    # --------------------------------
    # DELIVERIES DATA QUALITY CHECKS
    # --------------------------------

    add_issue(
        "deliveries",
        "delivery_id",
        "Duplicate delivery IDs",
        deliveries["delivery_id"].duplicated().sum()
    )

    valid_statuses = ["Shipped", "Pending", "Delivered"]

    add_issue(
        "deliveries",
        "delivery_status",
        "Missing or invalid delivery statuses",
        (
            deliveries["delivery_status"].isna()
            | ~deliveries["delivery_status"].isin(valid_statuses)
        ).sum()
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


if __name__ == "__main__":

    from src.ingestion import load_datasets

    orders, payments, deliveries = load_datasets()

    report = run_advanced_quality_checks(
        orders,
        payments,
        deliveries
    )

    print("\nADVANCED DATA QUALITY REPORT")
    print("=" * 50)

    if report.empty:
        print("No data quality issues detected.")

    else:
        print(report.to_string(index=False))

    report.to_csv(
        "reports/advanced_quality_report.csv",
        index=False
    )

    print("\nReport saved successfully!")