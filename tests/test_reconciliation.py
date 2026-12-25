
import pandas as pd
from src.reconciliation import reconcile_payments


def test_payment_reconciliation_detects_mismatch():
    orders = pd.DataFrame({
        "order_id": ["ORD001", "ORD002"],
        "quantity": [2, 1],
        "unit_price": [500, 1000]
    })

    payments = pd.DataFrame({
        "payment_id": ["PAY001", "PAY002"],
        "order_id": ["ORD001", "ORD002"],
        "payment_amount": [1000, 1200],
        "payment_status": ["SUCCESS", "SUCCESS"]
    })

    results = reconcile_payments(orders, payments)

    statuses = results.set_index("order_id")[
        "reconciliation_status"
    ]

    assert statuses["ORD001"] == "MATCHED"
    assert statuses["ORD002"] == "AMOUNT_MISMATCH"


def test_payment_reconciliation_detects_missing_order():
    orders = pd.DataFrame({
        "order_id": ["ORD001"],
        "quantity": [2],
        "unit_price": [500]
    })

    payments = pd.DataFrame({
        "payment_id": ["PAY001"],
        "order_id": ["ORD999"],
        "payment_amount": [1000],
        "payment_status": ["SUCCESS"]
    })

    results = reconcile_payments(orders, payments)

    statuses = results.set_index("order_id")[
        "reconciliation_status"
    ]

    assert statuses["ORD999"] == "ORDER_NOT_FOUND"
