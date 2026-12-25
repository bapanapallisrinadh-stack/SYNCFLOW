
import pandas as pd
from pathlib import Path


# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Output directory
PROCESSED_DIR = BASE_DIR / "data" / "processed"


# DAY 9: DELIVERY RECONCILIATION
def reconcile_deliveries(orders, deliveries):

    print("\nSYNCFLOW - DELIVERY RECONCILIATION")
    print("=" * 45)

    # Create copies
    orders = orders.copy()
    deliveries = deliveries.copy()

    # Select required order IDs
    order_ids = orders[["order_id"]]

    # Merge orders and deliveries
    reconciliation = order_ids.merge(
        deliveries,
        on="order_id",
        how="outer",
        indicator=True
    )

    # Identify delivery status
    def get_delivery_status(row):

        if row["_merge"] == "right_only":
            return "ORDER_NOT_FOUND"

        elif row["_merge"] == "left_only":
            return "DELIVERY_NOT_FOUND"

        else:
            return "DELIVERY_RECORD_FOUND"

    reconciliation["delivery_check"] = (
        reconciliation.apply(get_delivery_status, axis=1)
    )

    # Remove temporary merge column
    reconciliation = reconciliation.drop(columns=["_merge"])

    print("\nDELIVERY RECONCILIATION RESULTS")

    print(
        reconciliation[
            ["order_id", "delivery_id",
             "delivery_status", "delivery_check"]
        ]
    )

    print("\nDELIVERY STATUS SUMMARY")

    print(
        reconciliation["delivery_check"].value_counts()
    )

    return reconciliation


# Save delivery reconciliation report
def save_delivery_report(reconciliation):

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    reconciliation.to_csv(
        PROCESSED_DIR / "delivery_reconciliation_report.csv",
        index=False
    )

    exceptions = reconciliation[
        reconciliation["delivery_check"] != "DELIVERY_RECORD_FOUND"
    ]

    exceptions.to_csv(
        PROCESSED_DIR / "delivery_exception_report.csv",
        index=False
    )

    print("\nDELIVERY REPORTS SAVED SUCCESSFULLY!")
    print("Total records:", len(reconciliation))
    print("Exception records:", len(exceptions))
