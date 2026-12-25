
import pandas as pd


def clean_orders(orders):

    print("\nSYNCFLOW - DATA CLEANING")
    print("=" * 40)

    # Make a copy to preserve the original dataset
    cleaned_orders = orders.copy()

    print("\nOriginal records:", len(cleaned_orders))

    # Step 1: Remove duplicate rows
    cleaned_orders = cleaned_orders.drop_duplicates()

    # Step 2: Convert order_date into a date format
    cleaned_orders["order_date"] = pd.to_datetime(
        cleaned_orders["order_date"],
        errors="coerce"
    )

    # Step 3: Identify invalid records
    invalid_records = cleaned_orders[
        cleaned_orders["order_date"].isna()
        | cleaned_orders["quantity"].isna()
        | (cleaned_orders["quantity"] <= 0)
        | (cleaned_orders["unit_price"] <= 0)
    ]

    # Step 4: Keep valid records
    valid_orders = cleaned_orders.drop(invalid_records.index)

    print("\nDuplicate rows removed successfully.")
    print("Rejected records:", len(invalid_records))
    print("Valid records:", len(valid_orders))

    return valid_orders, invalid_records

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_DIR = BASE_DIR / "data" / "processed"
REJECTED_DIR = BASE_DIR / "data" / "rejected"


def save_cleaned_data(valid_orders, rejected_orders):

    # Create folders if they don't exist
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    REJECTED_DIR.mkdir(parents=True, exist_ok=True)

    # Save valid records
    valid_orders.to_csv(
        PROCESSED_DIR / "cleaned_orders.csv",
        index=False
    )

    # Save rejected records
    rejected_orders.to_csv(
        REJECTED_DIR / "rejected_orders.csv",
        index=False
    )

    print("\nDATA SAVING COMPLETED!")
    print("Valid data saved:", PROCESSED_DIR / "cleaned_orders.csv")
    print("Rejected data saved:", REJECTED_DIR / "rejected_orders.csv")
