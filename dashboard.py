
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

from src.db_connection import get_db_connection
from src.advanced_quality import run_advanced_quality_checks
from src.trust_passport import generate_trust_passport
from src.impact_radar import generate_impact_radar
from src.investigation_workbench import investigate_data_issue
from src.replay_compare import compare_pipeline_runs
from src.scenario_simulator import simulate_quality_scenario
from src.reliability_journal import generate_reliability_journal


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


# ============================================================
# SYNCFLOW PREMIUM DESIGN SYSTEM
# ============================================================

st.markdown(
    """
    <style>

    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@400;500;600&display=swap');

    :root {
        --sf-bg: #080D19;
        --sf-surface: #111A2B;
        --sf-surface-2: #172338;
        --sf-border: rgba(148, 163, 184, 0.15);
        --sf-text: #EDF3FC;
        --sf-muted: #91A2BA;
        --sf-blue: #60A5FA;
        --sf-cyan: #22D3EE;
        --sf-green: #34D399;
        --sf-red: #FB7185;
    }

    /* GLOBAL */

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif !important;
    }

    .stApp {
        background:
            radial-gradient(
                ellipse at 10% 0%,
                rgba(37, 99, 235, 0.13),
                transparent 35%
            ),
            radial-gradient(
                ellipse at 90% 15%,
                rgba(6, 182, 212, 0.07),
                transparent 30%
            ),
            var(--sf-bg);
        color: var(--sf-text);
    }

    [data-testid="stHeader"] {
        background: rgba(8, 13, 25, 0.82);
    }

    .block-container {
        max-width: 1600px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* SIDEBAR */

    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #101A2C 0%,
            #0C1525 100%
        );
        border-right: 1px solid var(--sf-border);
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.5rem;
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: var(--sf-muted);
    }

    [data-testid="stSidebar"] label {
        color: #CBD5E1 !important;
        font-weight: 500;
    }

    /* HEADINGS */

    h1, h2, h3 {
        color: var(--sf-text) !important;
        letter-spacing: -0.7px;
    }

    h1 {
        font-weight: 800 !important;
        letter-spacing: -1.2px;
    }

    h2 {
        font-weight: 700 !important;
    }

    h3 {
        font-weight: 650 !important;
    }

    p, li, label {
        color: #C4D0E0;
    }

    /* METRIC CARDS */

    [data-testid="stMetric"] {
        background: linear-gradient(
            145deg,
            #17263D,
            #111D31
        );
        border: 1px solid rgba(96, 165, 250, 0.20);
        border-radius: 16px;
        padding: 19px 20px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.16);
        transition: all 0.2s ease;
    }

    [data-testid="stMetric"]:hover {
        border-color: rgba(34, 211, 238, 0.45);
        transform: translateY(-2px);
        box-shadow: 0 14px 34px rgba(0, 0, 0, 0.24);
    }

    [data-testid="stMetricLabel"] {
        color: #9FB1C9 !important;
        font-size: 0.85rem !important;
        font-weight: 600 !important;
    }

    [data-testid="stMetricValue"] {
        color: #F1F7FF !important;
        font-size: 1.85rem !important;
        font-weight: 800 !important;
        font-family: 'Inter', sans-serif !important;
    }

    [data-testid="stMetricDelta"] {
        font-size: 0.78rem !important;
    }

    /* BUTTONS */

    .stButton > button,
    .stDownloadButton > button {
        border-radius: 10px;
        min-height: 2.65rem;
        font-family: 'Inter', sans-serif;
        font-weight: 650;
        transition: all 0.2s ease;
    }

    .stButton > button {
        background: linear-gradient(
            110deg,
            #2563EB,
            #0891B2
        );
        color: white;
        border: 1px solid rgba(96, 165, 250, 0.35);
    }

    .stButton > button:hover {
        border-color: #67E8F9;
        color: white;
        box-shadow: 0 5px 20px rgba(37, 99, 235, 0.25);
    }

    .stDownloadButton > button {
        background: #17263D;
        color: #93C5FD;
        border: 1px solid #315078;
    }

    .stDownloadButton > button:hover {
        background: #203653;
        border-color: #60A5FA;
        color: white;
    }

    /* INPUTS */

    [data-baseweb="input"],
    [data-baseweb="select"],
    [data-baseweb="textarea"] {
        background-color: #111D30;
        border-radius: 9px;
    }

    [data-baseweb="input"] input,
    [data-baseweb="textarea"] textarea {
        color: #E5EDF8;
    }

    /* DATA TABLES */

    [data-testid="stDataFrame"] {
        border: 1px solid var(--sf-border);
        border-radius: 13px;
        overflow: hidden;
    }

    /* CHARTS */

    [data-testid="stPlotlyChart"] {
        background: rgba(17, 26, 43, 0.55);
        border: 1px solid var(--sf-border);
        border-radius: 15px;
        padding: 8px;
    }

    /* ALERTS */

    [data-testid="stAlert"] {
        border-radius: 12px;
        border: 1px solid var(--sf-border);
    }

    /* DIVIDERS */

    hr {
        border-color: var(--sf-border);
    }

    /* CODE / TECHNICAL VALUES */

    code, pre {
        font-family: 'IBM Plex Mono', monospace !important;
    }

    /* SCROLLBAR */

    ::-webkit-scrollbar {
        width: 7px;
        height: 7px;
    }

    ::-webkit-scrollbar-track {
        background: #0B1220;
    }

    ::-webkit-scrollbar-thumb {
        background: #334A68;
        border-radius: 10px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: #60A5FA;
    }

    /* FOOTER */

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

page = st.sidebar.radio(
    "NAVIGATION",
    [
    "Overview",
    "Data Quality",
    "Advanced Quality",
    "Payment Reconciliation",
    "Delivery Reconciliation",
    "Pipeline History",
    "Performance Analytics",
    "Data Trust Passport",
    "Impact Radar",
    "Investigation Workbench",
    "Replay & Compare Lab",
    "Quality Scenario Simulator",
    "Reliability Journal",
    "Source Datasets"
]
)
page = st.sidebar.radio(
    "Select Dashboard Section",
    options=page,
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


# ============================================================
# PAGE 1: PREMIUM COMMAND CENTER
# ============================================================

if page == "Overview":

    st.markdown(
        """
        <div style="
            padding: 28px;
            border: 1px solid rgba(96,165,250,0.25);
            border-radius: 18px;
            background: linear-gradient(
                115deg,
                rgba(30,64,175,0.30),
                rgba(8,145,178,0.12),
                rgba(17,26,43,0.75)
            );
            margin-bottom: 24px;
        ">
            <div style="
                color: #67E8F9;
                font-size: 12px;
                font-weight: 700;
                letter-spacing: 2px;
            ">
                DATA TRUST COMMAND CENTER
            </div>
            <h1 style="
                margin: 10px 0 8px 0;
                font-size: 32px;
                color: #F1F7FF;
            ">
                Welcome to SYNCFLOW
            </h1>
            <p style="
                color: #B8C8DD;
                font-size: 14px;
                margin: 0;
            ">
                Monitor your data sources, investigate quality issues, and track reconciliation performance.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Actual pipeline status from database
    if pipeline_runs.empty:
        pipeline_status = "NO RUN HISTORY"
        status_color = "#FBBF24"

    else:
        latest_status = str(
            pipeline_runs.iloc[0]["execution_status"]
        ).upper()

        if latest_status == "SUCCESS":
            pipeline_status = "OPERATIONAL"
            status_color = "#34D399"

        elif latest_status == "FAILED":
            pipeline_status = "LAST RUN FAILED"
            status_color = "#FB7185"

        else:
            pipeline_status = latest_status
            status_color = "#FBBF24"

    st.markdown(
        f"""
        <div style="
            display: flex;
            align-items: center;
            gap: 10px;
            margin-bottom: 18px;
        ">
            <span style="
                width: 9px;
                height: 9px;
                border-radius: 50%;
                background: {status_color};
                display: inline-block;
            "></span>
            <span style="
                color: {status_color};
                font-size: 12px;
                font-weight: 700;
                letter-spacing: 1px;
            ">
                PIPELINE STATUS: {pipeline_status}
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )

    # KPI metrics
    st.subheader("Platform Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Orders",
        f"{total_orders:,}",
        help="Records currently stored in the orders table."
    )

    c2.metric(
        "Total Payments",
        f"{total_payments:,}",
        help="Records currently stored in the payments table."
    )

    c3.metric(
        "Total Deliveries",
        f"{total_deliveries:,}",
        help="Records currently stored in the deliveries table."
    )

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

    c4.metric(
        "Successful Runs",
        f"{successful_runs:,}",
        help="Successful pipeline runs in the displayed history."
    )

    st.divider()

    # Source data and reconciliation
    st.subheader("Data Operations")

    left, right = st.columns(2, gap="large")

    with left:

        st.markdown("#### Source Data Volume")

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
            text="Records",
            color="Dataset",
            color_discrete_sequence=[
                "#60A5FA",
                "#22D3EE",
                "#34D399"
            ]
        )

        fig.update_traces(
            textposition="outside",
            cliponaxis=False
        )

        fig.update_layout(
            height=360,
            showlegend=False,
            yaxis_title="Number of Records",
            xaxis_title="",
            margin=dict(l=15, r=20, t=35, b=25),
            bargap=0.45
        )

        st.plotly_chart(
            make_dark_chart(fig),
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with right:

        st.markdown("#### Payment Reconciliation")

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
                hole=0.62,
                color="Status",
                color_discrete_map={
                    "MATCHED": "#34D399",
                    "AMOUNT_MISMATCH": "#FB7185",
                    "PAYMENT_NOT_FOUND": "#FBBF24",
                    "ORDER_NOT_FOUND": "#A78BFA"
                }
            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent",
                hole=0.62
            )

            fig.update_layout(
                height=360,
                margin=dict(l=15, r=15, t=35, b=25),
                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=-0.15,
                    xanchor="center",
                    x=0.5
                )
            )

            st.plotly_chart(
                make_dark_chart(fig),
                use_container_width=True,
                config={"displayModeBar": False}
            )

        else:
            st.info("No payment reconciliation records available.")

    st.divider()

    # Quality snapshot
    st.subheader("Data Quality Snapshot")

    q1, q2, q3 = st.columns(3)

    q1.metric(
        "Order Quality Score",
        f"{quality_score:.1f}%"
    )

    q2.metric(
        "Clean Orders",
        f"{clean_records:,}"
    )

    q3.metric(
        "Orders Requiring Attention",
        f"{affected_records:,}"
    )

    st.progress(
        int(round(quality_score)),
        text=f"Order quality: {quality_score:.1f}%"
    )

    st.caption(
        "This score reflects the six order-level checks shown on the Data Quality page. "
        "It is not yet a combined score across all three datasets."
    )

    st.divider()

    # Dataset status
    st.subheader("Source Dataset Summary")

    dataset_summary = pd.DataFrame({
        "Dataset": ["Orders", "Payments", "Deliveries"],
        "Records": [
            total_orders,
            total_payments,
            total_deliveries
        ],
        "Database Status": [
            "Connected",
            "Connected",
            "Connected"
        ]
    })

    st.dataframe(
        dataset_summary,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Pipeline activity
    st.subheader("Recent Pipeline Activity")

    if pipeline_runs.empty:

        st.info("No pipeline execution history available.")

    else:

        display_columns = [
            column
            for column in [
                "run_id",
                "pipeline_name",
                "execution_status",
                "records_processed",
                "execution_time_seconds",
                "started_at",
                "completed_at"
            ]
            if column in pipeline_runs.columns
        ]

        st.dataframe(
            pipeline_runs[display_columns].head(8),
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

        # Horizontal chart keeps long quality-check labels readable.
        fig = px.bar(
            quality_breakdown.sort_values(
                "Issue Count",
                ascending=True
            ),
            x="Issue Count",
            y="Quality Check",
            orientation="h",
            text="Issue Count",
            color="Issue Count",
            color_continuous_scale=[
                "#2563EB",
                "#22D3EE"
            ],
            title="Data Quality Issues by Check"
        )

        fig.update_traces(
            textposition="outside",
            cliponaxis=False,
            marker_line_width=0,
            textfont=dict(
                family="Inter, sans-serif",
                size=12,
                color="#EAF2FF"
            )
        )

        fig.update_layout(
            height=430,
            showlegend=False,
            coloraxis_showscale=False,
            title=dict(
                text="Data Quality Issues by Check",
                x=0.02,
                xanchor="left",
                font=dict(
                    size=18,
                    color="#EDF3FC"
                )
            ),
            xaxis=dict(
                title="Number of Affected Records",
                rangemode="tozero",
                showgrid=True,
                gridcolor="rgba(148, 163, 184, 0.14)",
                zeroline=False,
                tickfont=dict(size=11)
            ),
            yaxis=dict(
                title="",
                autorange="reversed",
                showgrid=False,
                tickfont=dict(size=12)
            ),
            margin=dict(
                l=20,
                r=55,
                t=70,
                b=45
            ),
            bargap=0.38
        )

        st.plotly_chart(
            make_dark_chart(fig),
            use_container_width=True,
            config={"displayModeBar": False, "responsive": True}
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
# DATA TRUST PASSPORT
# ============================================================

elif page == "Data Trust Passport":

    st.header("Data Trust Passport")

    st.caption(
        "A dataset-level snapshot of completeness, duplicates "
        "and basic data health."
    )

    st.divider()

    # Generate Trust Passport
    passport = generate_trust_passport(
        orders,
        payments,
        deliveries
    )

    # Overall metrics
    total_records = int(passport["Total Records"].sum())

    total_missing = int(passport["Missing Values"].sum())

    total_duplicates = int(
        passport["Duplicate Records"].sum()
    )

    healthy_datasets = int(
        passport["Health Status"].eq("HEALTHY").sum()
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Records", total_records)
    col2.metric("Missing Values", total_missing)
    col3.metric("Duplicate Records", total_duplicates)
    col4.metric("Healthy Datasets", healthy_datasets)

    st.divider()

    st.subheader("Dataset Trust Overview")

    for _, row in passport.iterrows():

        with st.container(border=True):

            left, right = st.columns([3, 1])

            with left:

                st.subheader(row["Dataset"])
                st.caption(f"Last Checked: {row['Last Checked']}")

                st.write(
                    
                    f"Records: {row['Total Records']} | "
                    f"Columns: {row['Total Columns']}"
                    
                )

                st.write(
                    f"Missing values: {row['Missing Values']} | "
                    f"Duplicates: {row['Duplicate Records']}"
                )

            with right:
                

                if row["Health Status"] == "HEALTHY":
                    st.success("HEALTHY")
                    

                elif row["Health Status"] == "NO DATA":
                    st.warning("NO DATA")
                    

                else:
                    st.warning("NEEDS REVIEW")
                    
                    

    st.divider()

    st.subheader("Trust Passport Details")

    st.dataframe(
        passport,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Trust Passport",
        csv_bytes(passport),
        file_name="syncflow_trust_passport.csv",
        mime="text/csv"
    )

    st.info(
        "Note: HEALTHY currently means no missing values or "
        "duplicate rows were detected. Other validation rules "
        "are not included in this status yet."
    )
    # ============================================================
# DATA TRUST PASSPORT
# ============================================================
elif page == "Data Trust Passport":

    st.header("Data Trust Passport")
    st.caption(
        "A dataset-level overview of completeness, uniqueness, "
        "quality and freshness."
    )

    st.divider()

    # Generate the passport for all three datasets
    passport = generate_trust_passport(
        orders,
        payments,
        deliveries
    )

    # Summary metrics
    total_records = int(passport["Total Records"].sum())
    total_missing = int(passport["Missing Values"].sum())
    total_duplicates = int(passport["Duplicate Records"].sum())

    healthy_datasets = int(
        passport["Health Status"].eq("HEALTHY").sum()
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Records", total_records)
    col2.metric("Missing Values", total_missing)
    col3.metric("Duplicate Records", total_duplicates)
    col4.metric("Healthy Datasets", healthy_datasets)

    st.divider()

    # Dataset overview
    st.subheader("Dataset Trust Overview")

    for _, row in passport.iterrows():

        with st.container(border=True):

            left, right = st.columns([3, 1])

            with left:

                st.subheader(row["Dataset"])

                st.write(
                    f"Records: {row['Total Records']} | "
                    f"Columns: {row['Total Columns']}"
                )

                st.write(
                    f"Missing Values: {row['Missing Values']} | "
                    f"Duplicates: {row['Duplicate Records']}"
                )

                st.caption(
                    f"Last Checked: {row['Last Checked']}"
                )

                st.write(
                    f"Completeness: {row['Completeness (%)']}%"
                )

                st.progress(
                    min(
                        100,
                        max(
                            0,
                            int(row["Completeness (%)"])
                        )
                    )
                )

                st.write(
                    f"Uniqueness: {row['Uniqueness (%)']}%"
                )

                st.write(
                    f"Quality Score: {row['Quality Score (%)']}%"
                )

            with right:

                # Health status
                if row["Health Status"] == "HEALTHY":
                    st.success("HEALTHY")

                elif row["Health Status"] == "NO DATA":
                    st.warning("NO DATA")

                elif row["Health Status"] == "MODERATE":
                    st.warning("MODERATE")

                else:
                    st.error("NEEDS REVIEW")

                # Freshness status
                if row["Freshness Status"] == "FRESH":
                    st.success("FRESH")
                else:
                    st.warning("NO DATA")

    st.divider()

    # Detailed passport table
    st.subheader("Trust Passport Details")

    st.dataframe(
        passport,
        use_container_width=True,
        hide_index=True
    )

    # Download report
    st.download_button(
        "Download Trust Passport",
        csv_bytes(passport),
        file_name="syncflow_trust_passport.csv",
        mime="text/csv"
    )

    st.info(
        "Note: Freshness currently indicates whether records exist. "
        "Last Checked is the time this passport was generated. "
        "The quality score currently measures completeness and uniqueness, "
        "not every possible data validation rule."
    )

# ============================================================
# IMPACT RADAR
# ============================================================

elif page == "Impact Radar":

    st.header("Impact Radar")

    st.caption(
        "Identify data issues affecting related datasets."
    )

    impact_data = generate_impact_radar(
        orders,
        payments,
        deliveries
    )

    if impact_data.empty:

        st.success(
            "No cross-dataset reference issues detected."
        )

    else:

        total_issues = len(impact_data)
        affected_records = int(
            impact_data["Affected Records"].sum()
        )

        high_issues = int(
            (impact_data["Severity"] == "HIGH").sum()
        )

        medium_issues = int(
            (impact_data["Severity"] == "MEDIUM").sum()
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Impact Categories", total_issues)
        col2.metric("Affected Records", affected_records)
        col3.metric("High Severity", high_issues)
        col4.metric("Medium Severity", medium_issues)

        st.divider()

        st.subheader("Impact Distribution")

        severity_summary = (
            impact_data["Severity"]
            .value_counts()
            .rename_axis("Severity")
            .reset_index(name="Issues")
        )

        fig = px.bar(
            severity_summary,
            x="Severity",
            y="Issues",
            color="Severity",
            text="Issues",
            color_discrete_map={
                "HIGH": "#FB7185",
                "MEDIUM": "#FBBF24"
            }
        )

        fig.update_traces(textposition="outside")

        st.plotly_chart(
            make_dark_chart(fig),
            use_container_width=True
        )

        st.divider()

        st.subheader("Cross-Dataset Impact Details")

        selected_severity = st.selectbox(
            "Filter by severity",
            ["All", "HIGH", "MEDIUM"]
        )

        displayed_impacts = impact_data.copy()

        if selected_severity != "All":

            displayed_impacts = displayed_impacts[
                displayed_impacts["Severity"]
                == selected_severity
            ]

        st.dataframe(
            displayed_impacts,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Impact Report",
            csv_bytes(impact_data),
            file_name="syncflow_impact_radar.csv",
            mime="text/csv"
        )

# ============================================================
# INVESTIGATION WORKBENCH
# ============================================================

elif page == "Investigation Workbench":

    st.header("Investigation Workbench")

    st.caption(
        "Investigate cross-dataset data quality issues "
        "and inspect the affected records."
    )

    issue_options = [
        "Missing Order References in Payments",
        "Missing Order References in Deliveries",
        "Orders Without Payments",
        "Orders Without Deliveries"
    ]

    selected_issue = st.selectbox(
        "Select an issue to investigate",
        issue_options
    )

    investigation_data = investigate_data_issue(
        orders,
        payments,
        deliveries,
        selected_issue
    )

    st.divider()

    if investigation_data.empty:

        st.success(
            "No affected records found for this issue."
        )

    else:

        col1, col2 = st.columns(2)

        col1.metric(
            "Affected Records",
            len(investigation_data)
        )

        col2.metric(
            "Selected Investigation",
            selected_issue
        )

        st.subheader("Investigation Results")

        st.dataframe(
            investigation_data,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Investigation Report",
            csv_bytes(investigation_data),
            file_name="syncflow_investigation_report.csv",
            mime="text/csv"
        )

# ============================================================
# REPLAY & COMPARE LAB
# ============================================================

elif page == "Replay & Compare Lab":

    st.header("Replay & Compare Lab")

    st.caption(
        "Compare historical SYNCFLOW pipeline executions."
    )

    if pipeline_runs.empty:

        st.warning("No pipeline execution history available.")

    elif len(pipeline_runs) < 2:

        st.info(
            "At least two pipeline runs are required for comparison."
        )

    else:

        run_ids = pipeline_runs["run_id"].tolist()

        col1, col2 = st.columns(2)

        with col1:
            first_run_id = st.selectbox(
                "Select First Run",
                run_ids,
                index=0
            )

        with col2:
            second_run_id = st.selectbox(
                "Select Second Run",
                run_ids,
                index=1
            )

        if first_run_id == second_run_id:

            st.warning("Please select two different pipeline runs.")

        else:

            comparison = compare_pipeline_runs(
                pipeline_runs,
                first_run_id,
                second_run_id
            )

            if comparison.empty:

                st.error("Unable to compare the selected runs.")

            else:

                st.subheader("Pipeline Run Comparison")

                st.dataframe(
                    comparison,
                    use_container_width=True,
                    hide_index=True
                )

                st.download_button(
                    "Download Comparison Report",
                    csv_bytes(comparison),
                    file_name="syncflow_run_comparison.csv",
                    mime="text/csv"
                )

# ============================================================
# QUALITY SCENARIO SIMULATOR
# ============================================================

elif page == "Quality Scenario Simulator":

    st.header("Quality Scenario Simulator")

    st.caption(
        "Test proposed data-quality rules without modifying "
        "your original dataset."
    )

    col1, col2 = st.columns(2)

    with col1:
        minimum_quantity = st.number_input(
            "Minimum Allowed Quantity",
            min_value=1,
            value=1,
            step=1
        )

    with col2:
        minimum_unit_price = st.number_input(
            "Minimum Allowed Unit Price",
            min_value=1.0,
            value=1.0,
            step=10.0
        )

    require_customer_id = st.checkbox(
        "Require Customer ID",
        value=True
    )

    st.divider()

    if st.button("Run Quality Simulation"):

        scenario_results = simulate_quality_scenario(
            orders,
            minimum_quantity,
            minimum_unit_price,
            require_customer_id
        )

        passed_records = int(
            (scenario_results["Scenario Status"] == "PASS").sum()
        )

        failed_records = int(
            (scenario_results["Scenario Status"] == "FAIL").sum()
        )

        total_records = len(scenario_results)

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Records", total_records)
        col2.metric("Passed Records", passed_records)
        col3.metric("Failed Records", failed_records)

        st.subheader("Simulation Results")

        st.dataframe(
            scenario_results,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Scenario Report",
            csv_bytes(scenario_results),
            file_name="syncflow_scenario_report.csv",
            mime="text/csv"
        )


# ============================================================
# RELIABILITY JOURNAL
# ============================================================

elif page == "Reliability Journal":

    st.header("Reliability Journal")

    st.caption(
        "Review historical pipeline executions and recorded incidents."
    )

    journal = generate_reliability_journal(pipeline_runs)

    if journal.empty:

        st.info("No pipeline history is available yet.")

    else:

        high_count = int(
            (journal["Incident Severity"] == "HIGH").sum()
        )

        medium_count = int(
            (journal["Incident Severity"] == "MEDIUM").sum()
        )

        low_count = int(
            (journal["Incident Severity"] == "LOW").sum()
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("High Severity", high_count)
        col2.metric("Medium Severity", medium_count)
        col3.metric("Low Severity", low_count)

        st.divider()

        st.subheader("Pipeline Reliability History")

        st.dataframe(
            journal,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Reliability Journal",
            csv_bytes(journal),
            file_name="syncflow_reliability_journal.csv",
            mime="text/csv"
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