
from datetime import datetime
from src.db_connection import get_db_connection


def log_pipeline_run(
    pipeline_name,
    execution_status,
    records_processed=0,
    error_message=None,
    execution_time_seconds=None
):

    connection = get_db_connection()

    if connection is None:
        print("Unable to connect to database.")
        return

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO pipeline_runs (
                pipeline_name,
                execution_status,
                records_processed,
                completed_at,
                error_message,
                execution_time_seconds
            )
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (
                pipeline_name,
                execution_status,
                records_processed,
                datetime.now(),
                error_message,
                execution_time_seconds
            )
        )

        connection.commit()

        print("Pipeline execution logged successfully!")

    except Exception as error:

        connection.rollback()
        print("Pipeline logging error:", error)

    finally:
        connection.close()
