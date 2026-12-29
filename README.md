<p align="center">
  <img src="screenshots/syncflow-banner.png" width="100%" alt="SYNCFLOW Banner">
</p>

# SYNCFLOW
### Multi-Source Data Quality & Reconciliation Platform


SYNCFLOW is a Python-based data quality and reconciliation platform designed to validate data from multiple sources, identify inconsistencies, reconcile business records, and monitor pipeline execution.

It combines data validation, reconciliation, execution monitoring, and interactive analytics in a Streamlit dashboard.

## Key Features

- **Data Ingestion:** Loads source datasets for processing.
- **Data Cleaning:** Identifies duplicate, missing, and invalid records.
- **Advanced Quality Checks:** Detects cross-table data quality issues.
- **Payment Reconciliation:** Identifies payment mismatches and unmatched orders.
- **Delivery Reconciliation:** Detects delivery records that cannot be matched to orders.
- **Pipeline Monitoring:** Tracks execution status, processing information, and performance.
- **Data Trust Passport:** Presents data quality and trust metrics.
- **Investigation Workbench:** Helps investigate identified data issues.
- **Replay & Compare Lab:** Compares historical pipeline executions.
- **Quality Scenario Simulator:** Tests data quality under configurable validation scenarios.
- **Interactive Dashboard:** Provides visual insights into data quality and pipeline performance.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Database | PostgreSQL |
| Data Processing | Pandas |
| Dashboard | Streamlit |
| Visualizations | Plotly |
| Database Connectivity | Psycopg2 |
| Testing | Pytest |
| Development Environment | VS Code |
| Version Control | Git and GitHub |

## Project Architecture

```text
SYNCFLOW/
│
├── database/
│   └── schema.sql
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── rejected/
│
├── src/
│   ├── ingestion.py
│   ├── cleaning.py
│   ├── reconciliation.py
│   ├── delivery_reconciliation.py
│   ├── advanced_quality.py
│   ├── database_loader.py
│   ├── pipeline_logger.py
│   ├── performance_monitor.py
│   └── ...
│
├── tests/
├── main.py
├── dashboard.py
├── requirements.txt
├── .env.example
└── README.md

## System Architecture

![SYNCFLOW Architecture](screenshots/syncflow-architecture.png)

```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/bapanapallisrinadh-stack/SYNCFLOW.git
cd SYNCFLOW
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure database credentials

Create a `.env` file using `.env.example` as a reference.

Add your own PostgreSQL connection settings locally. Never commit real credentials to GitHub.

### 6. Run the pipeline

```bash
python main.py
```

### 7. Launch the dashboard

```bash
python -m streamlit run dashboard.py
```

## Live Dashboard

[Open SYNCFLOW Live Dashboard](https://syncflow.streamlit.app/)

## Database

SYNCFLOW uses PostgreSQL to store business records and pipeline execution history.

Main database tables include:

- `orders`
- `payments`
- `deliveries`
- `reconciliation_results`
- `pipeline_runs`

## Testing

Run the automated tests using:

```bash
pytest -v
```

## Project Objective

The objective of SYNCFLOW is to demonstrate how Python, SQL, data validation, reconciliation techniques, and dashboard development can be combined to build a practical data quality monitoring solution.

## Author

**Bapanapalli Srinadh**

- GitHub: [bapanapallisrinadh-stack](https://github.com/bapanapallisrinadh-stack)
- Project Repository: [SYNCFLOW](https://github.com/bapanapallisrinadh-stack/SYNCFLOW)

## Dashboard Preview

### Platform Overview
![Platform Overview](screenshots/overview.png)

### Data Quality
![Data Quality](screenshots/data-quality.png)

### Advanced Quality
![Advanced Quality](screenshots/advanced-quality.png)

### Payment Reconciliation
![Payment Reconciliation](screenshots/payment-reconciliation.png)

### Performance Analytics
![Performance Analytics](screenshots/performance-analytics.png)

### Replay & Compare
![Replay & Compare](screenshots/replay-compare.png)


---

*Developed as a practical portfolio project using Python, PostgreSQL, and Streamlit.*