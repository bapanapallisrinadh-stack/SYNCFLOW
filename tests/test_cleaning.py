
import pandas as pd
from src.cleaning import clean_orders


def test_clean_orders_removes_duplicates():
    data = {
        "order_id": ["ORD001", "ORD001", "ORD002"],
        "customer_id": ["CUST1", "CUST1", "CUST2"],
        "product_id": ["PROD1", "PROD1", "PROD2"],
        "order_date": [
            "2026-12-01",
            "2026-12-01",
            "2026-12-02"
        ],
        "quantity": [2, 2, 1],
        "unit_price": [500, 500, 1000]
    }

    orders = pd.DataFrame(data)

    valid_orders, rejected_orders = clean_orders(orders)

    assert len(valid_orders) == 2
    assert len(rejected_orders) == 0


def test_clean_orders_rejects_invalid_quantity():
    data = {
        "order_id": ["ORD001", "ORD002"],
        "customer_id": ["CUST1", "CUST2"],
        "product_id": ["PROD1", "PROD2"],
        "order_date": ["2026-12-01", "2026-12-02"],
        "quantity": [2, 0],
        "unit_price": [500, 1000]
    }

    orders = pd.DataFrame(data)

    valid_orders, rejected_orders = clean_orders(orders)

    assert len(valid_orders) == 1
    assert len(rejected_orders) == 1
