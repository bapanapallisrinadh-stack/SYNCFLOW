
from pathlib import Path
import pandas as pd
from src.db_connection import get_db_connection

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "incoming"


def validate_record_counts():
    print("\nSYNCFLOW - DATABASE VALIDATION")
    print("=" * 45)

    connection = get_db_connection()

    if connection is None:
        print("Validation stopped: database unavailable.")
        return

    try:
        cursor = connection.cursor()

        datasets = {
            "orders": "orders.csv",
            "payments": "payments.csv",
            "deliveries": "deliveries.csv"
        }

        for table, filename in datasets.items():
            csv_data = pd.read_csv(DATA_DIR / filename)

            if table == "orders":
                expected_count = len(csv_data.drop_duplicates())
            else:
                expected_count = len(csv_data)

            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            database_count = cursor.fetchone()[0]

            print(f"\nTable: {table}")
            print("CSV expected records:", expected_count)
            print("Database records:", database_count)

            if expected_count == database_count:
                print("Validation: PASSED")
            else:
                print("Validation: COUNT MISMATCH")

    except Exception as error:
        print("Validation failed:", error)

    finally:
        cursor.close()
        connection.close()
        print("\nValidation completed.")


if __name__ == "__main__":
    validate_record_counts()
