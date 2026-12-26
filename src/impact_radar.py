
import pandas as pd


def generate_impact_radar(orders, payments, deliveries):

    impacts = []

    # Check missing order IDs in payments
    missing_payment_orders = payments[
        ~payments["order_id"].isin(orders["order_id"])
    ]

    if not missing_payment_orders.empty:
        impacts.append({
            "Source Dataset": "Orders",
            "Affected Dataset": "Payments",
            "Issue": "Payments reference orders that do not exist",
            "Affected Records": len(missing_payment_orders),
            "Severity": "HIGH"
        })

    # Check missing order IDs in deliveries
    missing_delivery_orders = deliveries[
        ~deliveries["order_id"].isin(orders["order_id"])
    ]

    if not missing_delivery_orders.empty:
        impacts.append({
            "Source Dataset": "Orders",
            "Affected Dataset": "Deliveries",
            "Issue": "Deliveries reference orders that do not exist",
            "Affected Records": len(missing_delivery_orders),
            "Severity": "HIGH"
        })

    # Check orders without payment records
    orders_without_payments = orders[
        ~orders["order_id"].isin(payments["order_id"])
    ]

    if not orders_without_payments.empty:
        impacts.append({
            "Source Dataset": "Payments",
            "Affected Dataset": "Orders",
            "Issue": "Orders have no matching payment record",
            "Affected Records": len(orders_without_payments),
            "Severity": "MEDIUM"
        })

    # Check orders without delivery records
    orders_without_deliveries = orders[
        ~orders["order_id"].isin(deliveries["order_id"])
    ]

    if not orders_without_deliveries.empty:
        impacts.append({
            "Source Dataset": "Deliveries",
            "Affected Dataset": "Orders",
            "Issue": "Orders have no matching delivery record",
            "Affected Records": len(orders_without_deliveries),
            "Severity": "MEDIUM"
        })

    columns = [
        "Source Dataset",
        "Affected Dataset",
        "Issue",
        "Affected Records",
        "Severity"
    ]

    return pd.DataFrame(impacts, columns=columns)
