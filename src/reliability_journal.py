
import pandas as pd


def generate_reliability_journal(pipeline_runs):

    if pipeline_runs.empty:
        return pd.DataFrame()

    journal = pipeline_runs.copy()

    journal["Incident Severity"] = "LOW"

    journal.loc[
        journal["execution_status"].astype(str).str.upper() == "FAILED",
        "Incident Severity"
    ] = "HIGH"

    journal.loc[
        journal["execution_status"].astype(str).str.upper() == "PARTIAL",
        "Incident Severity"
    ] = "MEDIUM"

    journal["Incident Details"] = journal.apply(
        lambda row: (
            row["error_message"]
            if pd.notna(row["error_message"])
            and str(row["error_message"]).strip()
            else "No error details recorded"
        ),
        axis=1
    )

    return journal.sort_values(
        by="run_id",
        ascending=False
    ).reset_index(drop=True)
