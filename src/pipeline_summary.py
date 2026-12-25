
from pathlib import Path
from datetime import datetime


# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Reports directory
REPORTS_DIR = BASE_DIR / "reports"


def generate_pipeline_summary(
    orders,
    valid_orders,
    rejected_orders,
    payment_results,
    delivery_results
):

    print("\n" + "=" * 50)
    print("          SYNCFLOW PIPELINE SUMMARY")
    print("=" * 50)

    # Order statistics
    total_orders = len(orders)
    valid_count = len(valid_orders)
    rejected_count = len(rejected_orders)

    # Payment statistics
    payment_matched = (
        payment_results["reconciliation_status"] == "MATCHED"
    ).sum()

    payment_exceptions = (
        payment_results["reconciliation_status"] != "MATCHED"
    ).sum()

    # Delivery statistics
    delivery_matched = (
        delivery_results["delivery_check"] == "DELIVERY_RECORD_FOUND"
    ).sum()

    delivery_exceptions = (
        delivery_results["delivery_check"] != "DELIVERY_RECORD_FOUND"
    ).sum()

    # Display summary
    print("\nDATA CLEANING")
    print("-" * 30)
    print("Original orders:", total_orders)
    print("Valid orders:", valid_count)
    print("Rejected orders:", rejected_count)

    print("\nPAYMENT RECONCILIATION")
    print("-" * 30)
    print("Matched records:", payment_matched)
    print("Exception records:", payment_exceptions)

    print("\nDELIVERY RECONCILIATION")
    print("-" * 30)
    print("Delivery records found:", delivery_matched)
    print("Exception records:", delivery_exceptions)

    print("\nPipeline completed at:", datetime.now())

    # Save summary as a text report
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    summary_file = REPORTS_DIR / "pipeline_summary.txt"

    with open(summary_file, "w", encoding="utf-8") as file:

        file.write("SYNCFLOW PIPELINE SUMMARY\n")
        file.write("=" * 40 + "\n")

        file.write(f"Original orders: {total_orders}\n")
        file.write(f"Valid orders: {valid_count}\n")
        file.write(f"Rejected orders: {rejected_count}\n")

        file.write(f"Payment matched: {payment_matched}\n")
        file.write(f"Payment exceptions: {payment_exceptions}\n")

        file.write(f"Delivery records found: {delivery_matched}\n")
        file.write(f"Delivery exceptions: {delivery_exceptions}\n")

        file.write(f"Completed at: {datetime.now()}\n")

    print("\nPipeline summary saved:", summary_file)
