# SYNCFLOW – Multi-Source Data Quality & Reconciliation Platform

**SYNCFLOW** is a Python-based data engineering project that ingests, cleans, validates, and reconciles data from multiple sources. It uses PostgreSQL for data storage and Streamlit for interactive monitoring and visualization.

The platform focuses on data quality, cross-source reconciliation, database consistency, and pipeline reliability.

## Key Features

### Data Engineering
- **Multi-Source Data Ingestion:** Loads orders, payments, and deliveries from CSV datasets.
- **Data Cleaning:** Identifies duplicate records, missing values, and invalid data.
- **Data Profiling:** Examines dataset structure, data types, missing values, and duplicates.
- **Data Reconciliation:** Compares orders with payment and delivery records.
- **Database Integration:** Stores validated orders, payment records, and delivery records in PostgreSQL.

### Data Quality & Reliability
- **Data Quality Checks:** Detects missing values, invalid quantities, dates, and unmatched records.
- **Advanced Quality Analysis:** Performs additional cross-dataset quality checks.
- **Record-Level Validation:** Compares CSV records against PostgreSQL records to identify missing, unexpected, and changed records.
- **Database Change Detection:** Identifies newly inserted, updated, and unchanged records.
- **Pipeline Logging:** Tracks pipeline execution status, timestamps, and errors.
- **Performance Monitoring:** Measures pipeline execution time.

### Dashboard & Monitoring
- **Interactive Dashboard:** Built with Streamlit and Plotly.
- **Data Quality Dashboard:** Displays quality metrics and validation results.
- **Reconciliation Monitoring:** Presents payment and delivery exceptions.
- **Pipeline History:** Tracks previous execution results.
- **Performance Analytics:** Displays pipeline performance information.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Data processing and pipeline development |
| Pandas | Data manipulation and analysis |
| PostgreSQL | Relational database |
| SQL | Database operations |
| Streamlit | Interactive dashboard |
| Plotly | Data visualization |
| Pytest | Automated testing |
| Git & GitHub | Version control |

## Project Structure

```text
SYNCFLOW/
│
├── data/
│   ├── incoming/
│   ├── processed/
│   └── rejected/
│
├── src/
│   ├── ingestion.py
│   ├── profiling.py
│   ├── cleaning.py
│   ├── reconciliation.py
│   ├── delivery_reconciliation.py
│   ├── pipeline_summary.py
│   ├── db_connection.py
│   ├── database_loader.py
│   ├── data_validation.py
│   ├── quality_report.py
│   ├── pipeline_logger.py
│   ├── advanced_quality.py
│   ├── performance_monitor.py
│   ├── trust_passport.py
│   ├── impact_radar.py
│   ├── investigation_workbench.py
│   ├── replay_compare.py
│   ├── scenario_simulator.py
│   └── reliability_journal.py
│
├── tests/
│   ├── test_cleaning.py
│   ├── test_reconciliation.py
│   ├── test_delivery_reconciliation.py
│   ├── test_advanced_quality.py
│   └── test_data_validation.py
│
├── reports/
├── main.py
├── dashboard.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SYNCFLOW
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure PostgreSQL

Create a PostgreSQL database:

```sql
CREATE DATABASE syncflow_db;
```

Configure your root-level `.env` file:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=syncflow_db
DB_USER=postgres
DB_PASSWORD=your_password
```

Create the required database tables using the project's database SQL setup.

### 6. Run the complete pipeline

```bash
python main.py
```

The pipeline performs data ingestion, cleaning, payment reconciliation, delivery reconciliation, database loading, quality reporting, and record-level database validation.

### 7. Launch the dashboard

```bash
python -m streamlit run dashboard.py
```

### 8. Run automated tests

```bash
python -m pytest -v
```

**Latest verified test result: 19 passed.**

## Dashboard Modules

The dashboard includes the following modules:

1. Overview
2. Data Quality
3. Advanced Quality
4. Payment Reconciliation
5. Delivery Reconciliation
6. Pipeline History
7. Performance Analytics
8. Data Trust Passport
9. Impact Radar
10. Investigation Workbench
11. Replay & Compare Lab
12. Quality Scenario Simulator
13. Reliability Journal
14. Source Datasets

## Key Project Outcomes

The current sample dataset demonstrates:

| Metric | Result |
|---|---:|
| Original order records | 10 |
| Valid orders | 7 |
| Rejected orders | 2 |
| Duplicate rows removed | 1 |
| Payment records | 10 |
| Delivery records | 10 |
| Automated tests passed | 19 |

## Learning Outcomes

This project demonstrates practical implementation of:

- Python programming and data processing
- SQL and PostgreSQL database operations
- ETL pipeline development
- Data cleaning and profiling
- Payment and delivery reconciliation
- Record-level data validation
- Database change detection
- Pipeline monitoring and logging
- Interactive dashboard development
- Automated testing with Pytest

## Author

Developed as a practical Data Engineering portfolio project.