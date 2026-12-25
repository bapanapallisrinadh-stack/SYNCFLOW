import pandas as pd


def profile_dataset(name, dataframe):

    print("\n" + "=" * 45)
    print(f"DATA PROFILING REPORT: {name.upper()}")
    print("=" * 45)

    # Total records
    print("\nTotal Records:", len(dataframe))

    # Total columns
    print("Total Columns:", len(dataframe.columns))

    # Column names
    print("\nColumn Names:")
    print(list(dataframe.columns))

    # Missing values
    print("\nMissing Values:")
    print(dataframe.isnull().sum())

    # Duplicate rows
    print("\nDuplicate Rows:", dataframe.duplicated().sum())

    # Data types
    print("\nData Types:")
    print(dataframe.dtypes)

    # Basic information
    print("\nDataset Information:")
    dataframe.info()