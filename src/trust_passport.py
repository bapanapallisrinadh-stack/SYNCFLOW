
import pandas as pd
from datetime import datetime


def generate_trust_passport(orders, payments, deliveries):

    datasets = {
        "Orders": orders,
        "Payments": payments,
        "Deliveries": deliveries
    }

    passport_records = []

    for dataset_name, dataframe in datasets.items():

        # Calculate dataset information first
        total_records = len(dataframe)
        total_columns = len(dataframe.columns)

        missing_values = int(
            dataframe.isna().sum().sum()
        )

        duplicate_records = int(
            dataframe.duplicated().sum()
        )

        # Completeness score
        total_cells = total_records * total_columns

        if total_cells > 0:
            completeness = (
                (total_cells - missing_values) / total_cells
            ) * 100
        else:
            completeness = 0

        # Uniqueness score
        if total_records > 0:
            uniqueness = (
                (total_records - duplicate_records) / total_records
            ) * 100
        else:
            uniqueness = 0

        # Overall basic quality score
        quality_score = round(
            (completeness + uniqueness) / 2,
            2
        )

        # Health status
        if total_records == 0:
            health_status = "NO DATA"
        elif quality_score >= 95:
            health_status = "HEALTHY"
        elif quality_score >= 80:
            health_status = "MODERATE"
        else:
            health_status = "NEEDS REVIEW"

        # Freshness information
        last_updated = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        freshness_status = (
            "FRESH" if total_records > 0 else "NO DATA"
        )

        # Store results
        passport_records.append({
            "Dataset": dataset_name,
            "Total Records": total_records,
            "Total Columns": total_columns,
            "Missing Values": missing_values,
            "Duplicate Records": duplicate_records,
            "Completeness (%)": round(completeness, 2),
            "Uniqueness (%)": round(uniqueness, 2),
            "Quality Score (%)": quality_score,
            "Health Status": health_status,
            "Last Checked": last_updated,
            "Freshness Status": freshness_status
        })

    return pd.DataFrame(passport_records)
