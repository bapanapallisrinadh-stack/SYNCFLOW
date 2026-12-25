import pandas as pd
from pathlib import Path


# Find the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Location of incoming datasets
DATA_DIR = BASE_DIR / "data" / "incoming"


def load_datasets():

    print("\nSYNCFLOW - DATA INGESTION")
    print("=" * 40)

    # Load orders
    orders = pd.read_csv(DATA_DIR / "orders.csv")

    # Load payments
    payments = pd.read_csv(DATA_DIR / "payments.csv")

    # Load deliveries
    deliveries = pd.read_csv(DATA_DIR / "deliveries.csv")

    print("\nAll datasets loaded successfully!")

    return orders, payments, deliveries


def display_dataset_info(name, dataframe):

    print(f"\n{name.upper()} DATASET")
    print("-" * 40)

    print("Total records:", len(dataframe))

    print("Columns:")
    print(list(dataframe.columns))

    print("\nFirst 5 records:")
    print(dataframe.head())


if __name__ == "__main__":

    orders, payments, deliveries = load_datasets()

    display_dataset_info("Orders", orders)

    display_dataset_info("Payments", payments)

    display_dataset_info("Deliveries", deliveries)