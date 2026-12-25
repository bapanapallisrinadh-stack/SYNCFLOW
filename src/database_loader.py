
import pandas as pd
from pathlib import Path
from src.db_connection import get_db_connection

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "incoming"


def load_csv_to_database():
    print("\nSYNCFLOW - DATABASE LOADER")
    print("=" * 45)

    # Read CSV files
    orders = pd.read_csv(DATA_DIR / "orders.csv")
    payments = pd.read_csv(DATA_DIR / "payments.csv")
    deliveries = pd.read_csv(DATA_DIR / "deliveries.csv")

    connection = get_db_connection()

    if connection is None:
        print("Database loading stopped.")
        return

    try:
        cursor = connection.cursor()

        # Insert orders
        for _, row in orders.drop_duplicates().iterrows():
            order_date = pd.to_datetime(
                row["order_date"], errors="coerce"
            )

            if pd.isna(order_date):
                order_date = None
            else:
                order_date = order_date.date()

            quantity = (
                None if pd.isna(row["quantity"])
                else int(row["quantity"])
            )

            cursor.execute("""
                INSERT INTO orders
                (order_id, customer_id, product_id,
                 order_date, quantity, unit_price)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (order_id) DO NOTHING
            """, (
                row["order_id"],
                row["customer_id"],
                row["product_id"],
                order_date,
                quantity,
                row["unit_price"]
            ))

        # Insert payments
        for _, row in payments.iterrows():
            payment_date = pd.to_datetime(
                row["payment_date"], errors="coerce"
            )

            cursor.execute("""
                INSERT INTO payments
                (payment_id, order_id, payment_date,
                 payment_amount, payment_status)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (payment_id) DO NOTHING
            """, (
                row["payment_id"],
                row["order_id"],
                None if pd.isna(payment_date)
                else payment_date.date(),
                row["payment_amount"],
                row["payment_status"]
            ))

        # Insert deliveries
        for _, row in deliveries.iterrows():
            delivery_date = pd.to_datetime(
                row["delivery_date"], errors="coerce"
            )

            cursor.execute("""
                INSERT INTO deliveries
                (delivery_id, order_id, tracking_id,
                 delivery_date, delivery_status)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (delivery_id) DO NOTHING
            """, (
                row["delivery_id"],
                row["order_id"],
                row["tracking_id"],
                None if pd.isna(delivery_date)
                else delivery_date.date(),
                row["delivery_status"]
            ))

        connection.commit()

        print("\nCSV DATA INSERTED SUCCESSFULLY!")
        print("Orders:", len(orders.drop_duplicates()))
        print("Payments:", len(payments))
        print("Deliveries:", len(deliveries))

    except Exception as error:
        connection.rollback()
        print("\nDatabase loading failed!")
        print("Error:", error)

    finally:
        cursor.close()
        connection.close()
        print("\nDatabase connection closed.")


if __name__ == "__main__":
    load_csv_to_database()
