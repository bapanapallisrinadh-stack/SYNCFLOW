
from datetime import datetime
from unittest.mock import MagicMock, patch

import pytest

from src.pipeline_logger import log_pipeline_run


@patch("src.pipeline_logger.get_db_connection")
def test_successful_pipeline_logging(mock_connection):

    connection = MagicMock()
    cursor = MagicMock()

    mock_connection.return_value = connection
    connection.cursor.return_value = cursor

    started_at = datetime.now()

    log_pipeline_run(
        pipeline_name="SYNCFLOW",
        execution_status="SUCCESS",
        records_processed=30,
        execution_time_seconds=0.35,
        started_at=started_at
    )

    connection.commit.assert_called_once()
    cursor.execute.assert_called_once()

    query, values = cursor.execute.call_args.args

    assert "INSERT INTO pipeline_runs" in query
    assert values[0] == "SYNCFLOW"
    assert values[1] == "SUCCESS"
    assert values[2] == 30
    assert values[3] == started_at
    assert values[5] is None
    assert values[6] == 0.35

    cursor.close.assert_called_once()
    connection.close.assert_called_once()


@patch("src.pipeline_logger.get_db_connection")
def test_database_connection_failure(mock_connection):

    mock_connection.return_value = None

    with pytest.raises(ConnectionError):
        log_pipeline_run(
            pipeline_name="SYNCFLOW",
            execution_status="SUCCESS"
        )


@patch("src.pipeline_logger.get_db_connection")
def test_logging_failure_rolls_back(mock_connection):

    connection = MagicMock()
    cursor = MagicMock()

    mock_connection.return_value = connection
    connection.cursor.return_value = cursor

    cursor.execute.side_effect = Exception("Database error")

    with pytest.raises(Exception, match="Database error"):
        log_pipeline_run(
            pipeline_name="SYNCFLOW",
            execution_status="FAILED",
            error_message="Test failure"
        )

    connection.rollback.assert_called_once()
    cursor.close.assert_called_once()
    connection.close.assert_called_once()
