from src.db_connection import get_db_connection

connection = get_db_connection()

if connection:
    try:
        cursor = connection.cursor()

        tables = [
            "orders",
            "payments",
            "deliveries",
            "reconciliation_results",
            "pipeline_runs"
        ]

        print("\nSYNCFLOW - AIVEN DATABASE VERIFICATION")
        print("=" * 45)

        for table in tables:
            cursor.execute(f"SELECT COUNT(*) FROM {table};")
            count = cursor.fetchone()[0]
            print(f"{table}: {count} records")

        cursor.close()

    finally:
        connection.close()