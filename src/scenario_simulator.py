
import pandas as pd


def simulate_quality_scenario(
    orders,
    minimum_quantity=1,
    minimum_unit_price=1,
    require_customer_id=True
):

    results = orders.copy()

    results["Scenario Status"] = "PASS"
    results["Scenario Finding"] = "All selected rules passed"

    # Rule 1: Minimum quantity
    invalid_quantity = (
        pd.to_numeric(results["quantity"], errors="coerce")
        < minimum_quantity
    ) | pd.to_numeric(
        results["quantity"], errors="coerce"
    ).isna()

    results.loc[
        invalid_quantity,
        "Scenario Status"
    ] = "FAIL"

    results.loc[
        invalid_quantity,
        "Scenario Finding"
    ] = "Quantity is below the selected minimum or missing"

    # Rule 2: Minimum unit price
    invalid_price = (
        pd.to_numeric(results["unit_price"], errors="coerce")
        < minimum_unit_price
    ) | pd.to_numeric(
        results["unit_price"], errors="coerce"
    ).isna()

    results.loc[
        invalid_price,
        "Scenario Status"
    ] = "FAIL"

    results.loc[
        invalid_price,
        "Scenario Finding"
    ] = "Unit price is below the selected minimum or missing"

    # Rule 3: Customer ID required
    if require_customer_id:

        missing_customer = (
            results["customer_id"].isna()
            | results["customer_id"].astype(str).str.strip().eq("")
        )

        results.loc[
            missing_customer,
            "Scenario Status"
        ] = "FAIL"

        results.loc[
            missing_customer,
            "Scenario Finding"
        ] = "Customer ID is missing"

    return results
