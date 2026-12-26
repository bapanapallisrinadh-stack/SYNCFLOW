
import pandas as pd


def investigate_data_issue(
    orders,
    payments,
    deliveries,
    issue_type
):
    if issue_type == "Missing Order References in Payments":

        result = payments[
            ~payments["order_id"].isin(orders["order_id"])
        ].copy()

        result["Investigation Finding"] = (
            "Payment references an order that does not exist"
        )

        return result

    elif issue_type == "Missing Order References in Deliveries":

        result = deliveries[
            ~deliveries["order_id"].isin(orders["order_id"])
        ].copy()

        result["Investigation Finding"] = (
            "Delivery references an order that does not exist"
        )

        return result

    elif issue_type == "Orders Without Payments":

        result = orders[
            ~orders["order_id"].isin(payments["order_id"])
        ].copy()

        result["Investigation Finding"] = (
            "No matching payment record found"
        )

        return result

    elif issue_type == "Orders Without Deliveries":

        result = orders[
            ~orders["order_id"].isin(deliveries["order_id"])
        ].copy()

        result["Investigation Finding"] = (
            "No matching delivery record found"
        )

        return result

    return pd.DataFrame()
