
from pathlib import Path
import pandas as pd

from src.db_connection import get_db_connection


BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_DIR = BASE_DIR / "data" / "processed"
INCOMING_DIR = BASE_DIR / "data" / "incoming"


TABLE_CONFIG = {
    "orders": {
        "file": PROCESSED_DIR / "cleaned_orders.csv",
        "key": "order_id",
        "columns": [
            "order_id", "customer_id", "product_id",
            "order_date", "quantity", "unit_price"
        ],
        "dates": ["order_date"],
        "numbers": ["quantity", "unit_price"]
    },
    "payments": {
        "file": INCOMING_DIR / "payments.csv",
        "key": "payment_id",
        "columns": [
            "payment_id", "order_id", "payment_date",
            "payment_amount", "payment_status"
        ],
        "dates": ["payment_date"],
        "numbers": ["payment_amount"]
    },
    "deliveries": {
        "file": INCOMING_DIR / "deliveries.csv",
        "key": "delivery_id",
        "columns": [
            "delivery_id", "order_id", "tracking_id",
            "delivery_date", "delivery_status"
        ],
        "dates": ["delivery_date"],
        "numbers": []
    }
}


def normalize_dataframe(data, config):

    data = data[config["columns"]].copy()

    for column in config["dates"]:
        data[column] = pd.to_datetime(
            data[column], errors="coerce"
        ).dt.date

    for column in config["numbers"]:
        data[column] = pd.to_numeric(
            data[column], errors="coerce"
        )

    return data


def validate_record_counts():

    print("\nSYNCFLOW - RECORD-LEVEL DATABASE VALIDATION")
    print("=" * 55)

    connection = get_db_connection()

    if connection is None:
        raise ConnectionError(
            "Validation stopped: database unavailable."
        )

    cursor = None
    all_passed = True

    try:
        cursor = connection.cursor()

        for table, config in TABLE_CONFIG.items():

            print(f"\nVALIDATING TABLE: {table.upper()}")
            print("-" * 45)

            file_path = config["file"]

            if not file_path.exists():
                raise FileNotFoundError(
                    f"File not found: {file_path}"
                )

            csv_data = pd.read_csv(file_path)

            cursor.execute(
                f"SELECT {', '.join(config['columns'])} "
                f"FROM {table}"
            )

            database_rows = cursor.fetchall()

            database_data = pd.DataFrame(
                database_rows,
                columns=config["columns"]
            )

            csv_data = normalize_dataframe(csv_data, config)
            database_data = normalize_dataframe(
                database_data, config
            )

            key = config["key"]

            if csv_data[key].duplicated().any():
                raise ValueError(
                    f"Duplicate keys found in {file_path}"
                )

            if database_data[key].duplicated().any():
                raise ValueError(
                    f"Duplicate keys found in database table {table}"
                )

            csv_data = csv_data.set_index(key).sort_index()
            database_data = (
                database_data.set_index(key).sort_index()
            )

            missing_records = csv_data.index.difference(
                database_data.index
            )

            unexpected_records = database_data.index.difference(
                csv_data.index
            )

            common_records = csv_data.index.intersection(
                database_data.index
            )

            changed_records = (
                csv_data.loc[common_records]
                .compare(database_data.loc[common_records])
            )

            changed_count = len(changed_records.index.unique())

            print("CSV records:", len(csv_data))
            print("Database records:", len(database_data))
            print("Missing records:", len(missing_records))
            print("Unexpected records:", len(unexpected_records))
            print("Changed records:", changed_count)

            if (
                len(csv_data) == len(database_data)
                and len(missing_records) == 0
                and len(unexpected_records) == 0
                and changed_count == 0
            ):
                print("Validation: PASSED")
            else:
                print("Validation: FAILED")
                all_passed = False

        print("\n" + "=" * 55)

        if not all_passed:
            raise ValueError(
                "Record-level database validation failed."
            )

        print("OVERALL RECORD-LEVEL VALIDATION: PASSED")

    except Exception as error:
        connection.rollback()
        print("\nValidation error:", error)
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
        print("\nDatabase connection closed.")


if __name__ == "__main__":
    validate_record_counts()
