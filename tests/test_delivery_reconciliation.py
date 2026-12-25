
import pandas as pd
from src.delivery_reconciliation import reconcile_deliveries


def test_delivery_reconciliation_finds_matching_records():
    orders = pd.DataFrame({
        "order_id": ["ORD001"]
    })

    deliveries = pd.DataFrame({
        "delivery_id": ["DEL001"],
        "order_id": ["ORD001"],
        "delivery_status": ["Shipped"]
    })

    results = reconcile_deliveries(orders, deliveries)

    statuses = results.set_index("order_id")[
        "delivery_check"
    ]

    assert statuses["ORD001"] == "DELIVERY_RECORD_FOUND"


def test_delivery_reconciliation_finds_missing_deliveries():
    orders = pd.DataFrame({
        "order_id": ["ORD001"]
    })

    deliveries = pd.DataFrame({
        "delivery_id": ["DEL002"],
        "order_id": ["ORD002"],
        "delivery_status": ["Pending"]
    })

    results = reconcile_deliveries(orders, deliveries)

    statuses = results.set_index("order_id")[
        "delivery_check"
    ]

    assert statuses["ORD001"] == "DELIVERY_NOT_FOUND"
    assert statuses["ORD002"] == "ORDER_NOT_FOUND"
