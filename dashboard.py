
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

from src.db_connection import get_db_connection
from src.advanced_quality import run_advanced_quality_checks


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="SYNCFLOW | Data Quality Platform",
    page_icon="🔄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# PREMIUM DESIGN
# ============================================================

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif !important;
    }

    .stApp {
        background: linear-gradient(
            135deg,
            #0b1120 0%,
            #101b30 55%,
            #0b1425 100%
        );
        color: #e5eaf5;
    }

    [data-testid="stHeader"] {
        background: rgba(11, 17, 32, 0.85);
    }

    .block-container {
        max-width: 1500px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    [data-testid="stSidebar"] {
        background: #101a2d;
        border-right: 1px solid #263650;
    }

    h1, h2, h3 {
        color: #f3f6fc !important;
        letter-spacing: -0.6px;
    }

    h1 {
        font-weight: 800 !important;
    }

    h2, h3 {
        font-weight: 700 !important;
    }

    [data-testid="stMetric"] {
        background: linear-gradient(145deg, #172943, #142239);
        border: 1px solid #294362;
        border-radius: 14px;
        padding: 18px 20px;
        box-shadow: 0 8px 24px rgba(0,0,0,0.16);
    }

    [data-testid="stMetricLabel"] {
        color: #9db2cc !important;
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: #60a5fa !important;
        font-weight: 800;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid #294362;
        border-radius: 12px;
        overflow: hidden;
    }

    .stButton > button,
    .stDownloadButton > button {
        border-radius: 9px;
        font-weight: 600;
        min-height: 2.6rem;
    }

    .stButton > button {
        background: linear-gradient(90deg, #2563eb, #3b82f6);
        color: white;
        border: 0;
    }

    .stDownloadButton > button {
        background: #172943;
        color: #93c5fd;
        border: 1px solid #3b82f6;
    }

    [data-testid="stAlert"] {
        border-radius: 10px;
    }

    hr {
        border-color: #294362;
    }

    footer {
        visibility: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# DATABASE ACCESS
# ============================================================

@st.cache_data(ttl=30, show_spinner="Loading SYNCFLOW data...")
def load_database_data():

    connection = get_db_connection()

    if connection is None:
        raise ConnectionError(
            "PostgreSQL connection failed. Check your .env settings."
        )

    try:

        orders = pd.read_sql_query(
            "SELECT * FROM orders ORDER BY order_id",
            connection
        )

        payments = pd.read_sql_query(
            "SELECT * FROM payments ORDER BY payment_id",
            connection
        )

        deliveries = pd.read_sql_query(
            "SELECT * FROM deliveries ORDER BY delivery_id",
            connection
        )

        pipeline_runs = pd.read_sql_query(
            """
            SELECT
                run_id,
                pipeline_name,
                execution_status,
                records_processed,
                started_at,
                completed_at,
                error_message,
                execution_time_seconds
            FROM pipeline_runs
            ORDER BY run_id DESC
            LIMIT 100
            """,
            connection
        )

        return orders, payments, deliveries, pipeline_runs

    finally:
        connection.close()


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def csv_bytes(dataframe):
    return dataframe.to_csv(index=False).encode("utf-8")


def make_dark_chart(fig):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter, sans-serif",
            color="#d5deec"
        ),
        title_font=dict(
            color="#f3f6fc",
            size=18
        ),
        margin=dict(
            l=20,
            r=20,
            t=55,
            b=25
        ),
        legend=dict(
            font=dict(color="#d5deec")
        )
    )

    fig.update_xaxes(gridcolor="#263650")
    fig.update_yaxes(gridcolor="#263650")

    return fig


# ============================================================
# LOAD DATA
# ============================================================

try:

    orders, payments, deliveries, pipeline_runs = (
        load_database_data()
    )

except Exception as error:

    st.error(f"Unable to load dashboard data: {error}")

    st.info(
        "Check PostgreSQL, your .env file, "
        "and the database table structure."
    )

    st.stop()


# ============================================================
# VALIDATE DATABASE COLUMNS
# ============================================================

required_order_columns = {
    "order_id",
    "customer_id",
    "product_id",
    "order_date",
    "quantity",
    "unit_price"
}

required_payment_columns = {
    "payment_id",
    "order_id",
    "payment_amount",
    "payment_status"
}

required_delivery_columns = {
    "delivery_id",
    "order_id",
    "delivery_status"
}

missing = (
    required_order_columns - set(orders.columns)
    | required_payment_columns - set(payments.columns)
    | required_delivery_columns - set(deliveries.columns)
)

if missing:

    st.error(
        "Required database columns are missing: "
        + ", ".join(sorted(missing))
    )

    st.stop()


orders = orders.copy()
payments = payments.copy()
deliveries = deliveries.copy()
pipeline_runs = pipeline_runs.copy()


# ============================================================
# DATA PREPARATION
# ============================================================

orders["quantity"] = pd.to_numeric(
    orders["quantity"],
    errors="coerce"
)

orders["unit_price"] = pd.to_numeric(
    orders["unit_price"],
    errors="coerce"
)

orders["order_date"] = pd.to_datetime(
    orders["order_date"],
    errors="coerce"
)

orders["order_amount"] = (
    orders["quantity"] * orders["unit_price"]
)

payments["payment_amount"] = pd.to_numeric(
    payments["payment_amount"],
    errors="coerce"
)

if "execution_time_seconds" in pipeline_runs.columns:

    pipeline_runs["execution_time_seconds"] = pd.to_numeric(
        pipeline_runs["execution_time_seconds"],
        errors="coerce"
    )

total_orders = len(orders)
total_payments = len(payments)
total_deliveries = len(deliveries)

total_source_records = (
    total_orders + total_payments + total_deliveries
)


# ============================================================
# PAYMENT RECONCILIATION
# ============================================================

successful_payments = payments[
    payments["payment_status"]
    .fillna("")
    .astype(str)
    .str.upper()
    .eq("SUCCESS")
].copy()

payment_totals = (
    successful_payments
    .groupby("order_id", dropna=False)["payment_amount"]
    .sum(min_count=1)
    .reset_index()
)

payment_results = orders[
    ["order_id", "order_amount"]
].merge(
    payment_totals,
    on="order_id",
    how="outer",
    indicator=True
)


def payment_status(row):

    if row["_merge"] == "right_only":
        return "ORDER_NOT_FOUND"

    if row["_merge"] == "left_only":
        return "PAYMENT_NOT_FOUND"

    if pd.isna(row["payment_amount"]):
        return "PAYMENT_NOT_FOUND"

    if (
        pd.isna(row["order_amount"])
        or row["order_amount"] != row["payment_amount"]
    ):
        return "AMOUNT_MISMATCH"

    return "MATCHED"


payment_results["status"] = payment_results.apply(
    payment_status,
    axis=1
)


# ============================================================
# DELIVERY RECONCILIATION
# ============================================================

delivery_results = orders[
    ["order_id"]
].merge(
    deliveries[
        ["order_id", "delivery_id", "delivery_status"]
    ],
    on="order_id",
    how="outer",
    indicator=True
)


def delivery_status(row):

    if row["_merge"] == "left_only":
        return "DELIVERY_NOT_FOUND"

    if row["_merge"] == "right_only":
        return "ORDER_NOT_FOUND"

    return "DELIVERY_RECORD_FOUND"


delivery_results["reconciliation_status"] = (
    delivery_results.apply(
        delivery_status,
        axis=1
    )
)


# ============================================================
# DATA QUALITY METRICS
# ============================================================

quality_masks = {

    "Missing Customer ID":
        orders["customer_id"].isna(),

    "Missing Product ID":
        orders["product_id"].isna(),

    "Missing Quantity":
        orders["quantity"].isna(),

    "Invalid Quantity":
        orders["quantity"].notna()
        & (orders["quantity"] <= 0),

    "Missing Order Date":
        orders["order_date"].isna(),

    "Invalid Unit Price":
        orders["unit_price"].isna()
        | (orders["unit_price"] <= 0)
}

quality_breakdown = pd.DataFrame({

    "Quality Check": list(quality_masks.keys()),

    "Issue Count": [
        int(mask.sum())
        for mask in quality_masks.values()
    ]

})

issue_mask = pd.Series(
    False,
    index=orders.index
)

for mask in quality_masks.values():
    issue_mask |= mask

affected_records = int(issue_mask.sum())

clean_records = total_orders - affected_records

quality_score = (
    clean_records / total_orders * 100
    if total_orders else 0
)

invalid_orders = orders.loc[issue_mask].copy()


# ============================================================
# SIDEBAR NAVIGATION - ALL 8 PAGES
# ============================================================

st.sidebar.markdown("# 🔄 SYNCFLOW")

st.sidebar.caption(
    "DATA QUALITY & RECONCILIATION PLATFORM"
)

st.sidebar.divider()

pages = [
    "Overview",
    "Data Quality",
    "Advanced Quality",
    "Payment Reconciliation",
    "Delivery Reconciliation",
    "Pipeline History",
    "Performance Analytics",
    "Source Datasets"
]

page = st.sidebar.radio(
    "Select Dashboard Section",
    options=pages,
    index=0,
    key="dashboard_navigation"
)


# ============================================================
# GLOBAL FILTERS
# ============================================================

st.sidebar.divider()

st.sidebar.markdown("### Global Filters")

order_dates = orders["order_date"].dropna()

if not order_dates.empty:

    min_date = order_dates.min().date()
    max_date = order_dates.max().date()

    date_range = st.sidebar.date_input(
        "Order Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if isinstance(date_range, tuple) and len(date_range) == 2:

        start_date, end_date = date_range

    else:

        start_date = end_date = date_range

else:

    start_date = end_date = None


search_order = st.sidebar.text_input(
    "Search Order ID",
    placeholder="e.g. ORD001"
)


if st.sidebar.button(
    "↻ Refresh Dashboard",
    use_container_width=True
):

    load_database_data.clear()
    st.rerun()


st.sidebar.caption("Data cache refresh: 30 seconds")

st.sidebar.caption(
    f"Last refreshed: {datetime.now().strftime('%d %b %Y, %H:%M:%S')}"
)


# ============================================================
# APPLY FILTERS
# ============================================================

filtered_orders = orders.copy()

if start_date is not None and end_date is not None:

    filtered_orders = filtered_orders[
        filtered_orders["order_date"].dt.date.between(
            start_date,
            end_date
        )
    ]

if search_order:

    filtered_orders = filtered_orders[
        filtered_orders["order_id"]
        .astype(str)
        .str.contains(
            search_order,
            case=False,
            na=False
        )
    ]

selected_ids = filtered_orders["order_id"].dropna().unique()

filtered_payments = payment_results[
    payment_results["order_id"].isin(selected_ids)
].copy()

filtered_deliveries = delivery_results[
    delivery_results["order_id"].isin(selected_ids)
].copy()


if not search_order:

    unmatched_payments = payment_results[
        payment_results["_merge"] == "right_only"
    ]

    unmatched_deliveries = delivery_results[
        delivery_results["_merge"] == "right_only"
    ]

    filtered_payments = pd.concat(
        [filtered_payments, unmatched_payments]
    ).drop_duplicates()

    filtered_deliveries = pd.concat(
        [filtered_deliveries, unmatched_deliveries]
    ).drop_duplicates()


# ============================================================
# APP HEADER
# ============================================================

st.title("🔄 SYNCFLOW")

st.caption(
    "Multi-Source Data Quality & Reconciliation Platform"
)

st.divider()


# ============================================================
# PAGE 1: OVERVIEW
# ============================================================

if page == "Overview":

    st.header("Dashboard Overview")

    st.caption(
        "Live summary of source data, quality and reconciliation activity."
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Orders", total_orders)
    c2.metric("Total Payments", total_payments)
    c3.metric("Total Deliveries", total_deliveries)

    successful_runs = (
        int(
            pipeline_runs["execution_status"]
            .astype(str)
            .str.upper()
            .eq("SUCCESS")
            .sum()
        )
        if not pipeline_runs.empty else 0
    )

    c4.metric("Successful Runs", successful_runs)

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("Source Data Volume")

        volume = pd.DataFrame({
            "Dataset": ["Orders", "Payments", "Deliveries"],
            "Records": [
                total_orders,
                total_payments,
                total_deliveries
            ]
        })

        fig = px.bar(
            volume,
            x="Dataset",
            y="Records",
            text="Records"
        )

        st.plotly_chart(
            make_dark_chart(fig),
            use_container_width=True
        )

    with right:

        st.subheader("Payment Reconciliation")

        counts = (
            payment_results["status"]
            .value_counts()
            .rename_axis("Status")
            .reset_index(name="Records")
        )

        if not counts.empty:

            fig = px.pie(
                counts,
                names="Status",
                values="Records",
                hole=0.55
            )

            st.plotly_chart(
                make_dark_chart(fig),
                use_container_width=True
            )

    st.divider()

    st.subheader("Data Quality Snapshot")

    q1, q2, q3 = st.columns(3)

    q1.metric("Order Quality Score", f"{quality_score:.1f}%")
    q2.metric("Clean Orders", clean_records)
    q3.metric("Orders Requiring Attention", affected_records)

    st.progress(int(round(quality_score)))

    st.divider()

    st.subheader("Recent Pipeline Runs")

    if pipeline_runs.empty:

        st.info("No pipeline execution history available.")

    else:

        st.dataframe(
            pipeline_runs.head(8),
            use_container_width=True,
            hide_index=True
        )


# ============================================================
# PAGE 2: DATA QUALITY
# ============================================================

elif page == "Data Quality":

    st.header("Data Quality Monitoring")

    st.caption(
        "Identify incomplete and invalid order records."
    )

    q1, q2, q3 = st.columns(3)

    q1.metric("Order Quality Score", f"{quality_score:.1f}%")
    q2.metric("Clean Orders", clean_records)
    q3.metric("Affected Orders", affected_records)

    st.progress(int(round(quality_score)))

    st.info(
        "The quality score measures the percentage of order "
        "records with no detected issues across the six checks."
    )

    st.divider()

    st.subheader("Quality Checks")

    a, b, c = st.columns(3)

    a.metric(
        "Missing Customer IDs",
        int(quality_masks["Missing Customer ID"].sum())
    )

    b.metric(
        "Missing Product IDs",
        int(quality_masks["Missing Product ID"].sum())
    )

    c.metric(
        "Missing Quantities",
        int(quality_masks["Missing Quantity"].sum())
    )

    d, e, f = st.columns(3)

    d.metric(
        "Invalid Quantities",
        int(quality_masks["Invalid Quantity"].sum())
    )

    e.metric(
        "Missing Order Dates",
        int(quality_masks["Missing Order Date"].sum())
    )

    f.metric(
        "Invalid Unit Prices",
        int(quality_masks["Invalid Unit Price"].sum())
    )

    st.divider()

    left, right = st.columns([1.2, 1])

    with left:

        st.subheader("Issues by Category")

        fig = px.bar(
            quality_breakdown,
            x="Quality Check",
            y="Issue Count",
            text="Issue Count"
        )

        fig.update_xaxes(tickangle=-25)

        st.plotly_chart(
            make_dark_chart(fig),
            use_container_width=True
        )

    with right:

        st.subheader("Quality Check Details")

        st.dataframe(
            quality_breakdown,
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    st.subheader("Orders Requiring Attention")

    if invalid_orders.empty:

        st.success("No order data quality issues found.")

    else:

        st.dataframe(
            invalid_orders,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Data Quality Report",
            csv_bytes(invalid_orders),
            file_name="syncflow_data_quality_report.csv",
            mime="text/csv"
        )


# ============================================================
# PAGE 3: ADVANCED QUALITY
# ============================================================

elif page == "Advanced Quality":

    st.header("Advanced Data Quality")

    st.caption(
        "Detailed validation across orders, payments and deliveries."
    )

    try:

        advanced_report = run_advanced_quality_checks(
            orders,
            payments,
            deliveries
        )

        if advanced_report.empty:

            st.success("No data quality issues detected.")

        else:

            total_issues = int(
                advanced_report["records_affected"].sum()
            )

            affected_checks = len(advanced_report)

            affected_datasets = (
                advanced_report["dataset"].nunique()
            )

            c1, c2, c3 = st.columns(3)

            c1.metric("Total Issue Instances", total_issues)
            c2.metric("Issue Categories", affected_checks)
            c3.metric("Affected Datasets", affected_datasets)

            st.divider()

            st.subheader("Issues by Dataset")

            dataset_summary = (
                advanced_report
                .groupby("dataset")["records_affected"]
                .sum()
                .reset_index()
            )

            fig = px.bar(
                dataset_summary,
                x="dataset",
                y="records_affected",
                color="dataset",
                text="records_affected",
                title="Data Quality Issues by Dataset"
            )

            st.plotly_chart(
                make_dark_chart(fig),
                use_container_width=True
            )

            st.subheader("Detailed Quality Report")

            st.dataframe(
                advanced_report,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download Advanced Quality Report",
                csv_bytes(advanced_report),
                file_name="advanced_quality_report.csv",
                mime="text/csv"
            )

    except Exception as error:

        st.error(
            f"Unable to generate advanced quality report: {error}"
        )


# ============================================================
# PAGE 4: PAYMENT RECONCILIATION
# ============================================================

elif page == "Payment Reconciliation":

    st.header("Payment Reconciliation")

    st.caption(
        "Compare successful payment totals with expected order amounts."
    )

    matched = int(
        payment_results["status"].eq("MATCHED").sum()
    )

    exceptions = len(payment_results) - matched

    p1, p2, p3 = st.columns(3)

    p1.metric("Matched", matched)
    p2.metric("Exceptions", exceptions)
    p3.metric("Reconciliation Records", len(payment_results))

    st.divider()

    status_options = (
        ["All"]
        + sorted(
            payment_results["status"]
            .dropna()
            .unique()
            .tolist()
        )
    )

    selected_status = st.selectbox(
        "Filter by payment result",
        status_options
    )

    shown = filtered_payments.copy()

    if selected_status != "All":

        shown = shown[
            shown["status"] == selected_status
        ]

    counts = (
        shown["status"]
        .value_counts()
        .rename_axis("Status")
        .reset_index(name="Records")
    )

    if not counts.empty:

        fig = px.bar(
            counts,
            x="Status",
            y="Records",
            text="Records"
        )

        st.plotly_chart(
            make_dark_chart(fig),
            use_container_width=True
        )

    st.subheader("Payment Reconciliation Results")

    clean_display = shown.drop(
        columns=["_merge"],
        errors="ignore"
    )

    st.dataframe(
        clean_display,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Payment Report",
        csv_bytes(clean_display),
        file_name="syncflow_payment_reconciliation_report.csv",
        mime="text/csv"
    )


# ============================================================
# PAGE 5: DELIVERY RECONCILIATION
# ============================================================

elif page == "Delivery Reconciliation":

    st.header("Delivery Reconciliation")

    st.caption(
        "Check whether orders have corresponding delivery records."
    )

    delivery_counts = (
        delivery_results["reconciliation_status"]
        .value_counts()
    )

    d1, d2, d3 = st.columns(3)

    d1.metric(
        "Delivery Records Found",
        int(delivery_counts.get("DELIVERY_RECORD_FOUND", 0))
    )

    d2.metric(
        "Missing Deliveries",
        int(delivery_counts.get("DELIVERY_NOT_FOUND", 0))
    )

    d3.metric(
        "Orders Not Found",
        int(delivery_counts.get("ORDER_NOT_FOUND", 0))
    )

    st.divider()

    status_options = (
        ["All"]
        + sorted(
            delivery_results["reconciliation_status"]
            .dropna()
            .unique()
            .tolist()
        )
    )

    selected_status = st.selectbox(
        "Filter by delivery result",
        status_options
    )

    shown = filtered_deliveries.copy()

    if selected_status != "All":

        shown = shown[
            shown["reconciliation_status"] == selected_status
        ]

    counts = (
        shown["reconciliation_status"]
        .value_counts()
        .rename_axis("Status")
        .reset_index(name="Records")
    )

    if not counts.empty:

        fig = px.bar(
            counts,
            x="Status",
            y="Records",
            text="Records"
        )

        st.plotly_chart(
            make_dark_chart(fig),
            use_container_width=True
        )

    st.subheader("Delivery Reconciliation Results")

    clean_display = shown.drop(
        columns=["_merge"],
        errors="ignore"
    )

    st.dataframe(
        clean_display,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Delivery Report",
        csv_bytes(clean_display),
        file_name="syncflow_delivery_reconciliation_report.csv",
        mime="text/csv"
    )


# ============================================================
# PAGE 6: PIPELINE HISTORY
# ============================================================

elif page == "Pipeline History":

    st.header("Pipeline Execution Monitor")

    st.caption(
        "Review pipeline runs and execution outcomes."
    )

    if pipeline_runs.empty:

        st.info("No pipeline execution history found.")

    else:

        success_count = int(
            pipeline_runs["execution_status"]
            .astype(str)
            .str.upper()
            .eq("SUCCESS")
            .sum()
        )

        failed_count = int(
            pipeline_runs["execution_status"]
            .astype(str)
            .str.upper()
            .eq("FAILED")
            .sum()
        )

        h1, h2, h3 = st.columns(3)

        h1.metric("Recent Runs", len(pipeline_runs))
        h2.metric("Successful Runs", success_count)
        h3.metric("Failed Runs", failed_count)

        st.divider()

        run_filter = st.selectbox(
            "Execution Status",
            ["All"]
            + sorted(
                pipeline_runs["execution_status"]
                .dropna()
                .astype(str)
                .unique()
                .tolist()
            )
        )

        shown = pipeline_runs.copy()

        if run_filter != "All":

            shown = shown[
                shown["execution_status"].astype(str) == run_filter
            ]

        st.dataframe(
            shown,
            use_container_width=True,
            hide_index=True
        )

        run_counts = (
            pipeline_runs["execution_status"]
            .value_counts()
            .rename_axis("Status")
            .reset_index(name="Runs")
        )

        if not run_counts.empty:

            fig = px.pie(
                run_counts,
                names="Status",
                values="Runs",
                hole=0.5
            )

            st.plotly_chart(
                make_dark_chart(fig),
                use_container_width=True
            )

        if "error_message" in shown.columns:

            failures = shown[
                shown["error_message"].notna()
                & shown["error_message"]
                .astype(str)
                .str.strip()
                .ne("")
            ]

            if not failures.empty:

                st.subheader("Recorded Errors")

                st.dataframe(
                    failures[
                        [
                            "run_id",
                            "execution_status",
                            "error_message"
                        ]
                    ],
                    use_container_width=True,
                    hide_index=True
                )


# ============================================================
# PAGE 7: PERFORMANCE ANALYTICS
# ============================================================

elif page == "Performance Analytics":

    st.header("Pipeline Performance Analytics")

    st.caption(
        "Monitor execution duration and processing performance over time."
    )

    if (
        not pipeline_runs.empty
        and "execution_time_seconds" in pipeline_runs.columns
    ):

        performance_data = pipeline_runs.copy()

        performance_data["execution_time_seconds"] = pd.to_numeric(
            performance_data["execution_time_seconds"],
            errors="coerce"
        )

        performance_data = performance_data.dropna(
            subset=["execution_time_seconds"]
        )

        if not performance_data.empty:

            total_runs = len(performance_data)

            average_time = (
                performance_data["execution_time_seconds"].mean()
            )

            fastest_time = (
                performance_data["execution_time_seconds"].min()
            )

            slowest_time = (
                performance_data["execution_time_seconds"].max()
            )

            c1, c2, c3, c4 = st.columns(4)

            c1.metric("Recorded Runs", total_runs)

            c2.metric(
                "Average Time",
                f"{average_time:.4f} sec"
            )

            c3.metric(
                "Fastest Run",
                f"{fastest_time:.4f} sec"
            )

            c4.metric(
                "Slowest Run",
                f"{slowest_time:.4f} sec"
            )

            st.divider()

            st.subheader("Execution Time History")

            performance_data = performance_data.sort_values(
                "run_id"
            )

            fig = px.line(
                performance_data,
                x="run_id",
                y="execution_time_seconds",
                color="execution_status",
                markers=True,
                title="Pipeline Execution Time by Run",
                labels={
                    "run_id": "Pipeline Run ID",
                    "execution_time_seconds": "Execution Time (seconds)"
                }
            )

            st.plotly_chart(
                make_dark_chart(fig),
                use_container_width=True
            )

            st.divider()

            st.subheader("Performance Records")

            display_columns = [
                column
                for column in [
                    "run_id",
                    "pipeline_name",
                    "execution_status",
                    "records_processed",
                    "execution_time_seconds",
                    "completed_at"
                ]
                if column in performance_data.columns
            ]

            st.dataframe(
                performance_data[display_columns],
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download Performance History",
                csv_bytes(performance_data),
                file_name="pipeline_performance.csv",
                mime="text/csv"
            )

        else:

            st.info(
                "No execution-time records are available yet. "
                "Run the pipeline to collect performance data."
            )

    else:

        st.info(
            "Pipeline execution history is unavailable."
        )


# ============================================================
# PAGE 8: SOURCE DATASETS
# ============================================================

elif page == "Source Datasets":

    st.header("Source Dataset Explorer")

    st.caption(
        "Search, inspect and export records loaded into PostgreSQL."
    )

    dataset_name = st.selectbox(
        "Choose a dataset",
        ["Orders", "Payments", "Deliveries"]
    )

    dataset_map = {
        "Orders": orders,
        "Payments": payments,
        "Deliveries": deliveries
    }

    selected_data = dataset_map[dataset_name].copy()

    search_value = st.text_input(
        "Search within selected dataset",
        placeholder="Enter an ID or value"
    )

    if search_value:

        matches = selected_data.astype(str).apply(
            lambda column: column.str.contains(
                search_value,
                case=False,
                na=False
            )
        ).any(axis=1)

        selected_data = selected_data[matches]

    c1, c2 = st.columns(2)

    c1.metric("Matching Records", len(selected_data))
    c2.metric("Total Columns", len(selected_data.columns))

    st.dataframe(
        selected_data,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Dataset Information")

    information = pd.DataFrame({

        "Column": selected_data.columns,

        "Data Type": [
            str(dtype)
            for dtype in selected_data.dtypes
        ],

        "Missing Values": [
            int(selected_data[column].isna().sum())
            for column in selected_data.columns
        ]

    })

    st.dataframe(
        information,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        f"Download {dataset_name} Dataset",
        csv_bytes(selected_data),
        file_name=f"syncflow_{dataset_name.lower()}_dataset.csv",
        mime="text/csv"
    )


# ==========================================
# SYNCFLOW FOOTER
# ==========================================

st.markdown(
    """
<div style="text-align: center; padding: 30px 15px; margin-top: 30px; border-top: 1px solid rgba(148, 163, 184, 0.2);">

<h3 style="color: #60A5FA; font-size: 24px; font-weight: 700; margin-bottom: 10px;">
SYNCFLOW
</h3>

<p style="color: #94A3B8; font-size: 14px; margin-bottom: 8px;">
Multi-Source Data Quality & Reconciliation Platform
</p>

<p style="color: #64748B; font-size: 12px; margin-bottom: 0;">
Built with Python · PostgreSQL · Pandas · Streamlit · Plotly
</p>

</div>
""",
    unsafe_allow_html=True
)