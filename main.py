
import time
from datetime import datetime

from src.pipeline_logger import log_pipeline_run
from src.ingestion import load_datasets
from src.cleaning import clean_orders, save_cleaned_data
from src.reconciliation import (
    reconcile_payments,
    save_reconciliation_reports
)
from src.delivery_reconciliation import (
    reconcile_deliveries,
    save_delivery_report
)
from src.pipeline_summary import generate_pipeline_summary
from src.database_loader import load_csv_to_database
from src.quality_report import generate_quality_report
from src.data_validation import validate_record_counts


def run_pipeline():

    started_at = datetime.now()
    start_time = time.perf_counter()

    print("\n" + "=" * 55)
    print("          SYNCFLOW - COMPLETE DATA PIPELINE")
    print("=" * 55)

    records_processed = 0

    try:
        # Step 1: Data ingestion
        orders, payments, deliveries = load_datasets()

        records_processed = (
            len(orders) + len(payments) + len(deliveries)
        )

        # Step 2: Data cleaning
        valid_orders, rejected_orders = clean_orders(orders)

        save_cleaned_data(valid_orders, rejected_orders)

        # Step 3: Payment reconciliation
        payment_results = reconcile_payments(
            valid_orders, payments
        )

        save_reconciliation_reports(payment_results)

        # Step 4: Delivery reconciliation
        delivery_results = reconcile_deliveries(
            valid_orders, deliveries
        )

        save_delivery_report(delivery_results)

        # Step 5: Pipeline summary
        generate_pipeline_summary(
            orders,
            valid_orders,
            rejected_orders,
            payment_results,
            delivery_results
        )

        # Step 6: Database loading
        load_csv_to_database()

        # Step 7: Data quality report
        generate_quality_report()

        # Step 8: Database validation
        validate_record_counts()

        execution_time = time.perf_counter() - start_time

        # Step 9: Log successful execution
        log_pipeline_run(
            pipeline_name="SYNCFLOW",
            execution_status="SUCCESS",
            records_processed=records_processed,
            execution_time_seconds=round(execution_time, 4),
            started_at=started_at
        )

        print("\n" + "=" * 55)
        print("SYNCFLOW PIPELINE COMPLETED!")
        print(f"Total execution time: {execution_time:.4f} seconds")
        print("=" * 55)

    except Exception as error:

        execution_time = time.perf_counter() - start_time

        print("\nSYNCFLOW PIPELINE FAILED!")
        print("Error:", error)

        log_pipeline_run(
            pipeline_name="SYNCFLOW",
            execution_status="FAILED",
            records_processed=records_processed,
            error_message=str(error),
            execution_time_seconds=round(execution_time, 4),
            started_at=started_at
        )

        raise


if __name__ == "__main__":
    run_pipeline()
