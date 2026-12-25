import pandas as pd

from src.advanced_quality import run_advanced_quality_checks


def create_test_data():

    orders = pd.DataFrame({
        "order_id": ["ORD001", "ORD002", "ORD002"],
        "customer_id": ["CUST101", "CUST102", None],
        "product_id": ["PROD01", "PROD02", "PROD03"],
        "order_date": [
            "2026-12-01",
            "INVALID",
            "2026-12-03"
        ],
        "quantity": [2, None, 0],
        "unit_price": [500, 1200, 300]
    })

    payments = pd.DataFrame({
        "payment_id": ["PAY001", "PAY002"],
        "order_id": ["ORD001", "ORD002"],
        "payment_amount": [1000, -500],
        "payment_status": ["Success", "Success"]
    })

    deliveries = pd.DataFrame({
        "delivery_id": ["DEL001", "DEL002"],
        "order_id": ["ORD001", "ORD002"],
        "delivery_status": ["Shipped", "Unknown"]
    })

    return orders, payments, deliveries


def test_duplicate_order_ids_detected():

    orders, payments, deliveries = create_test_data()

    report = run_advanced_quality_checks(
        orders,
        payments,
        deliveries
    )

    duplicate_issue = report[
        report["issue"] == "Duplicate order IDs"
    ]

    assert duplicate_issue["records_affected"].iloc[0] == 1


def test_invalid_order_dates_detected():

    orders, payments, deliveries = create_test_data()

    report = run_advanced_quality_checks(
        orders,
        payments,
        deliveries
    )

    date_issue = report[
        report["issue"] == "Missing or invalid order dates"
    ]

    assert date_issue["records_affected"].iloc[0] == 1


def test_invalid_quantities_detected():

    orders, payments, deliveries = create_test_data()

    report = run_advanced_quality_checks(
        orders,
        payments,
        deliveries
    )

    quantity_issue = report[
        report["issue"] == "Missing or non-positive quantities"
    ]

    assert quantity_issue["records_affected"].iloc[0] == 2


def test_invalid_payment_amounts_detected():

    orders, payments, deliveries = create_test_data()

    report = run_advanced_quality_checks(
        orders,
        payments,
        deliveries
    )

    payment_issue = report[
        report["issue"] == "Missing or non-positive payment amounts"
    ]

    assert payment_issue["records_affected"].iloc[0] == 1


def test_invalid_delivery_status_detected():

    orders, payments, deliveries = create_test_data()

    report = run_advanced_quality_checks(
        orders,
        payments,
        deliveries
    )

    delivery_issue = report[
        report["issue"] == "Missing or invalid delivery statuses"
    ]

    assert delivery_issue["records_affected"].iloc[0] == 1