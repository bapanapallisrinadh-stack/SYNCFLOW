
from pathlib import Path
from datetime import datetime
from src.db_connection import get_db_connection

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"


def generate_quality_report():
    print("\nSYNCFLOW - AUTOMATED DATA QUALITY REPORT")
    print("=" * 50)

    connection = get_db_connection()

    if connection is None:
        print("Report generation stopped.")
        return

    cursor = None

    try:
        cursor = connection.cursor()

        checks = {
            "Missing customer IDs": """
                SELECT COUNT(*) FROM orders
                WHERE customer_id IS NULL
            """,
            "Missing product IDs": """
                SELECT COUNT(*) FROM orders
                WHERE product_id IS NULL
            """,
            "Missing quantities": """
                SELECT COUNT(*) FROM orders
                WHERE quantity IS NULL
            """,
            "Missing order dates": """
                SELECT COUNT(*) FROM orders
                WHERE order_date IS NULL
            """,
            "Invalid quantities": """
                SELECT COUNT(*) FROM orders
                WHERE quantity <= 0
            """,
            "Invalid unit prices": """
                SELECT COUNT(*) FROM orders
                WHERE unit_price <= 0
            """,
            "Payments without matching orders": """
                SELECT COUNT(*)
                FROM payments p
                LEFT JOIN orders o ON p.order_id = o.order_id
                WHERE o.order_id IS NULL
            """,
            "Deliveries without matching orders": """
                SELECT COUNT(*)
                FROM deliveries d
                LEFT JOIN orders o ON d.order_id = o.order_id
                WHERE o.order_id IS NULL
            """
        }

        results = []

        for check_name, query in checks.items():
            cursor.execute(query)
            issue_count = cursor.fetchone()[0]

            results.append((check_name, issue_count))
            print(f"{check_name}: {issue_count}")

        REPORTS_DIR.mkdir(parents=True, exist_ok=True)

        report_path = REPORTS_DIR / "data_quality_report.txt"

        with open(report_path, "w", encoding="utf-8") as file:
            file.write("SYNCFLOW DATA QUALITY REPORT\n")
            file.write("=" * 45 + "\n")
            file.write(
                f"Generated: {datetime.now()}\n\n"
            )

            for check_name, issue_count in results:
                file.write(
                    f"{check_name}: {issue_count}\n"
                )

            file.write("\nTotal issues across checks: ")
            file.write(str(sum(count for _, count in results)))

        print("\nQuality report saved:", report_path)

    except Exception as error:
        print("Quality report failed:", error)

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
        print("Database connection closed.")


if __name__ == "__main__":
    generate_quality_report()
