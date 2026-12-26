
import pandas as pd
import pytest

from src import data_validation


class FakeCursor:

    def __init__(self, database_data):
        self.database_data = database_data
        self.current_table = None
        self.closed = False

    def execute(self, query):
        for table in self.database_data:
            if f"FROM {table}" in query:
                self.current_table = table
                return

        raise ValueError("Unexpected SQL query")

    def fetchall(self):
        return self.database_data[self.current_table]

    def close(self):
        self.closed = True


class FakeConnection:

    def __init__(self, database_data):
        self.database_data = database_data
        self.committed = False
        self.rolled_back = False
        self.closed = False
        self.fake_cursor = FakeCursor(database_data)

    def cursor(self):
        return self.fake_cursor

    def rollback(self):
        self.rolled_back = True

    def close(self):
        self.closed = True


@pytest.fixture
def sample_data():

    return {
        "orders": pd.DataFrame([
            {
                "order_id": "ORD001",
                "customer_id": "CUST001",
                "product_id": "PROD001",
                "order_date": "2026-12-01",
                "quantity": 2,
                "unit_price": 1000
            }
        ]),

        "payments": pd.DataFrame([
            {
                "payment_id": "PAY001",
                "order_id": "ORD001",
                "payment_date": "2026-12-02",
                "payment_amount": 2000,
                "payment_status": "Success"
            }
        ]),

        "deliveries": pd.DataFrame([
            {
                "delivery_id": "DEL001",
                "order_id": "ORD001",
                "tracking_id": "TRACK001",
                "delivery_date": "2026-12-03",
                "delivery_status": "Shipped"
            }
        ])
    }


def prepare_test(monkeypatch, sample_data, database_data):

    connection = FakeConnection(database_data)

    monkeypatch.setattr(
        data_validation,
        "get_db_connection",
        lambda: connection
    )

    def fake_read_csv(file_path):
        for table, config in data_validation.TABLE_CONFIG.items():
            if file_path == config["file"]:
                return sample_data[table].copy()

        raise FileNotFoundError(file_path)

    monkeypatch.setattr(
        data_validation.pd,
        "read_csv",
        fake_read_csv
    )

    return connection


def make_database_data(sample_data):

    database_data = {}

    for table, config in data_validation.TABLE_CONFIG.items():

        dataframe = data_validation.normalize_dataframe(
            sample_data[table],
            config
        )

        database_data[table] = list(
            dataframe.itertuples(index=False, name=None)
        )

    return database_data


def test_matching_records_pass_validation(
    monkeypatch, sample_data, capsys
):

    database_data = make_database_data(sample_data)

    connection = prepare_test(
        monkeypatch,
        sample_data,
        database_data
    )

    data_validation.validate_record_counts()

    output = capsys.readouterr().out

    assert "OVERALL RECORD-LEVEL VALIDATION: PASSED" in output
    assert "Changed records: 0" in output
    assert connection.closed
    assert connection.fake_cursor.closed


def test_changed_record_fails_validation(
    monkeypatch, sample_data
):

    database_data = make_database_data(sample_data)

    # Change the existing payment amount in the database
    payment = list(database_data["payments"][0])
    payment[3] = 2500

    database_data["payments"] = [tuple(payment)]

    connection = prepare_test(
        monkeypatch,
        sample_data,
        database_data
    )

    with pytest.raises(ValueError):
        data_validation.validate_record_counts()

    assert connection.rolled_back
    assert connection.closed


def test_missing_record_fails_validation(
    monkeypatch, sample_data
):

    database_data = make_database_data(sample_data)

    # Remove the order from the database
    database_data["orders"] = []

    connection = prepare_test(
        monkeypatch,
        sample_data,
        database_data
    )

    with pytest.raises(ValueError):
        data_validation.validate_record_counts()

    assert connection.rolled_back
    assert connection.closed


def test_unexpected_record_fails_validation(
    monkeypatch, sample_data
):

    database_data = make_database_data(sample_data)

    # Add an unexpected order to the database
    database_data["orders"].append(
        (
            "ORD999",
            "CUST999",
            "PROD999",
            pd.Timestamp("2026-12-10").date(),
            1,
            500
        )
    )

    connection = prepare_test(
        monkeypatch,
        sample_data,
        database_data
    )

    with pytest.raises(ValueError):
        data_validation.validate_record_counts()

    assert connection.rolled_back
    assert connection.closed


def test_duplicate_csv_record_fails_validation(
    monkeypatch, sample_data
):

    duplicate_orders = pd.concat(
        [
            sample_data["orders"],
            sample_data["orders"]
        ],
        ignore_index=True
    )

    sample_data["orders"] = duplicate_orders

    database_data = make_database_data(sample_data)

    connection = prepare_test(
        monkeypatch,
        sample_data,
        database_data
    )

    with pytest.raises(ValueError, match="Duplicate keys"):
        data_validation.validate_record_counts()

    assert connection.rolled_back
    assert connection.closed
