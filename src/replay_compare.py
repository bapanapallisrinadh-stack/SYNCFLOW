
import pandas as pd


def compare_pipeline_runs(run_history, first_run_id, second_run_id):

    first_run = run_history[
        run_history["run_id"] == first_run_id
    ]

    second_run = run_history[
        run_history["run_id"] == second_run_id
    ]

    if first_run.empty or second_run.empty:
        return pd.DataFrame()

    first_run = first_run.iloc[0]
    second_run = second_run.iloc[0]

    comparison = [
        {
            "Metric": "Execution Status",
            "First Run": first_run["execution_status"],
            "Second Run": second_run["execution_status"]
        },
        {
            "Metric": "Records Processed",
            "First Run": first_run["records_processed"],
            "Second Run": second_run["records_processed"]
        },
        {
            "Metric": "Execution Time (Seconds)",
            "First Run": first_run["execution_time_seconds"],
            "Second Run": second_run["execution_time_seconds"]
        }
    ]

    return pd.DataFrame(comparison)
