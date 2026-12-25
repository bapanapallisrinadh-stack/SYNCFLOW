# SYNCFLOW – Multi-Source Data Quality & Reconciliation Platform

SYNCFLOW is a Python-based data engineering project designed to ingest, clean, validate, and reconcile data from multiple sources. It uses PostgreSQL for data storage and Streamlit for interactive data visualization and monitoring.

## Key Features

- **Multi-Source Data Ingestion:** Loads orders, payments, and deliveries from CSV files.
- **Data Cleaning:** Handles duplicate records, missing values, and invalid data.
- **Data Profiling:** Analyzes dataset structure, data types, missing values, and duplicates.
- **Payment Reconciliation:** Compares order amounts with successful payment records and identifies mismatches.
- **Delivery Reconciliation:** Identifies matching and missing delivery records.
- **Data Quality Checks:** Detects missing values, invalid quantities, dates, and unmatched records.
- **Advanced Quality Analysis:** Identifies additional data quality issues across datasets.
- **PostgreSQL Integration:** Stores source data and reconciliation results.
- **Pipeline Logging:** Records pipeline execution status and duration.
- **Performance Monitoring:** Measures pipeline execution time.
- **Interactive Dashboard:** Displays data quality metrics, reconciliation results, pipeline history, and performance analytics.
- **Automated Testing:** Includes 11 passing tests using pytest.

## Technology Stack

- Python 3.13
- Pandas
- PostgreSQL
- SQL
- Streamlit
- Plotly
- Pytest
- VS Code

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
│   └── performance_monitor.py
│
├── tests/
│   ├── test_cleaning.py
│   ├── test_reconciliation.py
│   ├── test_delivery_reconciliation.py
│   └── test_advanced_quality.py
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

Create a PostgreSQL database named:

```sql
CREATE DATABASE syncflow_db;
```

Configure your database credentials in a root-level `.env` file:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=syncflow_db
DB_USER=postgres
DB_PASSWORD=your_password
```

Create the required database tables using the project's database SQL setup.

### 6. Run the data pipeline

```bash
python main.py
```

### 7. Load data into PostgreSQL

```bash
python -m src.database_loader
```

### 8. Run data validation

```bash
python -m src.data_validation
```

### 9. Generate the data quality report

```bash
python -m src.quality_report
```

### 10. Launch the dashboard

```bash
python -m streamlit run dashboard.py
```

## Run Automated Tests

Execute:

```bash
python -m pytest -v
```

Latest test result:

**11 passed in 1.54 seconds**

## Dashboard Modules

1. Overview
2. Data Quality
3. Advanced Quality
4. Payment Reconciliation
5. Delivery Reconciliation
6. Pipeline History
7. Performance Analytics
8. Source Datasets

## Learning Outcomes

This project demonstrates practical implementation of:

- Python-based data processing
- SQL and PostgreSQL database operations
- Data quality validation
- ETL pipeline concepts
- Data reconciliation
- Pipeline monitoring
- Interactive data visualization
- Automated testing

## Author

Developed as a practical Data Engineering portfolio project.