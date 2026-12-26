
from datetime import datetime
from src.db_connection import get_db_connection


def log_pipeline_run(
    pipeline_name,
    execution_status,
    records_processed=0,
    error_message=None,
    execution_time_seconds=None,
    started_at=None
):
    connection = get_db_connection()

    if connection is None:
        raise ConnectionError(
            "Unable to connect to database for pipeline logging."
        )

    cursor = None

    try:
        cursor = connection.cursor()

        completed_at = datetime.now()

        if started_at is None:
            started_at = completed_at

        query = """
            INSERT INTO pipeline_runs (
                pipeline_name,
                execution_status,
                records_processed,
                started_at,
                completed_at,
                error_message,
                execution_time_seconds
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (
                pipeline_name,
                execution_status,
                records_processed,
                started_at,
                completed_at,
                error_message,
                execution_time_seconds
            )
        )

        connection.commit()
        print("Pipeline execution logged successfully!")

    except Exception as error:
        connection.rollback()
        print("Pipeline logging error:", error)
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
