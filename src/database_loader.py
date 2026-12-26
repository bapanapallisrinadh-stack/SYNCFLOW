
import pandas as pd
from pathlib import Path

from src.db_connection import get_db_connection


BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_DIR = BASE_DIR / "data" / "processed"
INCOMING_DIR = BASE_DIR / "data" / "incoming"


def load_csv_to_database():

    print("\nSYNCFLOW - DATABASE LOADER")
    print("=" * 45)

    orders_file = PROCESSED_DIR / "cleaned_orders.csv"
    payments_file = INCOMING_DIR / "payments.csv"
    deliveries_file = INCOMING_DIR / "deliveries.csv"

    required_files = [
        orders_file,
        payments_file,
        deliveries_file
    ]

    for file_path in required_files:
        if not file_path.exists():
            raise FileNotFoundError(
                f"Required file not found: {file_path}"
            )

    orders = pd.read_csv(orders_file)
    payments = pd.read_csv(payments_file)
    deliveries = pd.read_csv(deliveries_file)

    connection = get_db_connection()

    if connection is None:
        raise ConnectionError(
            "Could not connect to PostgreSQL."
        )

    cursor = None

    stats = {
        "orders": {"inserted": 0, "updated": 0, "unchanged": 0},
        "payments": {"inserted": 0, "updated": 0, "unchanged": 0},
        "deliveries": {"inserted": 0, "updated": 0, "unchanged": 0}
    }

    try:
        cursor = connection.cursor()

        # ORDERS
        for _, row in orders.iterrows():

            order_date = pd.to_datetime(
                row["order_date"], errors="coerce"
            )

            values = (
                row["order_id"],
                row["customer_id"],
                row["product_id"],
                None if pd.isna(order_date) else order_date.date(),
                int(row["quantity"]),
                row["unit_price"]
            )

            cursor.execute("""
                INSERT INTO orders (
                    order_id, customer_id, product_id,
                    order_date, quantity, unit_price
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (order_id) DO UPDATE SET
                    customer_id = EXCLUDED.customer_id,
                    product_id = EXCLUDED.product_id,
                    order_date = EXCLUDED.order_date,
                    quantity = EXCLUDED.quantity,
                    unit_price = EXCLUDED.unit_price
                WHERE (
                    orders.customer_id,
                    orders.product_id,
                    orders.order_date,
                    orders.quantity,
                    orders.unit_price
                ) IS DISTINCT FROM (
                    EXCLUDED.customer_id,
                    EXCLUDED.product_id,
                    EXCLUDED.order_date,
                    EXCLUDED.quantity,
                    EXCLUDED.unit_price
                )
                RETURNING (xmax = 0) AS inserted;
            """, values)

            result = cursor.fetchone()

            if result is None:
                stats["orders"]["unchanged"] += 1
            elif result[0]:
                stats["orders"]["inserted"] += 1
            else:
                stats["orders"]["updated"] += 1

        # PAYMENTS
        for _, row in payments.iterrows():

            payment_date = pd.to_datetime(
                row["payment_date"], errors="coerce"
            )

            values = (
                row["payment_id"],
                row["order_id"],
                None if pd.isna(payment_date) else payment_date.date(),
                row["payment_amount"],
                row["payment_status"]
            )

            cursor.execute("""
                INSERT INTO payments (
                    payment_id, order_id, payment_date,
                    payment_amount, payment_status
                )
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (payment_id) DO UPDATE SET
                    order_id = EXCLUDED.order_id,
                    payment_date = EXCLUDED.payment_date,
                    payment_amount = EXCLUDED.payment_amount,
                    payment_status = EXCLUDED.payment_status
                WHERE (
                    payments.order_id,
                    payments.payment_date,
                    payments.payment_amount,
                    payments.payment_status
                ) IS DISTINCT FROM (
                    EXCLUDED.order_id,
                    EXCLUDED.payment_date,
                    EXCLUDED.payment_amount,
                    EXCLUDED.payment_status
                )
                RETURNING (xmax = 0) AS inserted;
            """, values)

            result = cursor.fetchone()

            if result is None:
                stats["payments"]["unchanged"] += 1
            elif result[0]:
                stats["payments"]["inserted"] += 1
            else:
                stats["payments"]["updated"] += 1

        # DELIVERIES
        for _, row in deliveries.iterrows():

            delivery_date = pd.to_datetime(
                row["delivery_date"], errors="coerce"
            )

            values = (
                row["delivery_id"],
                row["order_id"],
                row["tracking_id"],
                None if pd.isna(delivery_date) else delivery_date.date(),
                row["delivery_status"]
            )

            cursor.execute("""
                INSERT INTO deliveries (
                    delivery_id, order_id, tracking_id,
                    delivery_date, delivery_status
                )
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (delivery_id) DO UPDATE SET
                    order_id = EXCLUDED.order_id,
                    tracking_id = EXCLUDED.tracking_id,
                    delivery_date = EXCLUDED.delivery_date,
                    delivery_status = EXCLUDED.delivery_status
                WHERE (
                    deliveries.order_id,
                    deliveries.tracking_id,
                    deliveries.delivery_date,
                    deliveries.delivery_status
                ) IS DISTINCT FROM (
                    EXCLUDED.order_id,
                    EXCLUDED.tracking_id,
                    EXCLUDED.delivery_date,
                    EXCLUDED.delivery_status
                )
                RETURNING (xmax = 0) AS inserted;
            """, values)

            result = cursor.fetchone()

            if result is None:
                stats["deliveries"]["unchanged"] += 1
            elif result[0]:
                stats["deliveries"]["inserted"] += 1
            else:
                stats["deliveries"]["updated"] += 1

        connection.commit()

        print("\nDATABASE LOADING COMPLETED!")

        for table, counts in stats.items():
            print(f"\n{table.upper()}")
            print("Inserted:", counts["inserted"])
            print("Updated:", counts["updated"])
            print("Unchanged:", counts["unchanged"])

    except Exception as error:
        connection.rollback()
        print("\nDatabase loading failed!")
        print("Error:", error)
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
        print("\nDatabase connection closed.")


if __name__ == "__main__":
    load_csv_to_database()
