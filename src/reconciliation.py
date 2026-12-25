
import pandas as pd
from pathlib import Path


# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Output directory
PROCESSED_DIR = BASE_DIR / "data" / "processed"


# DAY 7: PAYMENT RECONCILIATION
def reconcile_payments(orders, payments):

    print("\nSYNCFLOW - PAYMENT RECONCILIATION")
    print("=" * 45)

    # Create copies of datasets
    orders = orders.copy()
    payments = payments.copy()

    # Calculate total order amount
    orders["order_amount"] = (
        orders["quantity"] * orders["unit_price"]
    )

    # Select successful payments
    successful_payments = payments[
        payments["payment_status"].astype(str).str.lower() == "success"
    ].copy()

    # Calculate total payment amount for each order
    payment_summary = successful_payments.groupby(
        "order_id",
        as_index=False
    )["payment_amount"].sum()

    # Merge orders and payments
    reconciliation = orders.merge(
        payment_summary,
        on="order_id",
        how="outer",
        indicator=True
    )

    # Identify reconciliation status
    def get_status(row):

        if row["_merge"] == "right_only":
            return "ORDER_NOT_FOUND"

        elif row["_merge"] == "left_only":
            return "PAYMENT_NOT_FOUND"

        elif row["order_amount"] != row["payment_amount"]:
            return "AMOUNT_MISMATCH"

        else:
            return "MATCHED"

    reconciliation["reconciliation_status"] = (
        reconciliation.apply(get_status, axis=1)
    )

    # Remove temporary merge column
    econciliation = reconciliation.drop(columns=["_merge"])

    print("\nRECONCILIATION RESULTS")

    print(
        reconciliation[
            [
                "order_id",
                "order_amount",
                "payment_amount",
                "reconciliation_status"
            ]
        ]
    )

    print("\nSTATUS SUMMARY")

    print(
        reconciliation["reconciliation_status"].value_counts()
    )

    return reconciliation


# DAY 8: SAVE RECONCILIATION REPORTS
def save_reconciliation_reports(reconciliation):

    # Create output folder
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    # Save complete reconciliation report
    reconciliation.to_csv(
        PROCESSED_DIR / "reconciliation_report.csv",
        index=False
    )

    # Identify records requiring investigation
    exceptions = reconciliation[
        reconciliation["reconciliation_status"] != "MATCHED"
    ].copy()

    # Save exception report
    exceptions.to_csv(
        PROCESSED_DIR / "exception_report.csv",
        index=False
    )

    print("\n" + "=" * 45)
    print("RECONCILIATION REPORTS SAVED SUCCESSFULLY!")
    print("=" * 45)

    print("Total records:", len(reconciliation))
    print("Matched records:", len(reconciliation) - len(exceptions))
    print("Exception records:", len(exceptions))

    print("\nSaved files:")
    print("1. data/processed/reconciliation_report.csv")
    print("2. data/processed/exception_report.csv")
