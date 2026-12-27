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
- **Database Change Detection:** Identifies newly inserted, updated, and unchanged records.

### Data Quality & Reliability
- **Data Quality Checks:** Detects missing values, invalid quantities, dates, and unmatched records.
- **Advanced Quality Analysis:** Performs additional cross-dataset quality checks.
- **Record-Level Validation:** Compares CSV records against PostgreSQL records to identify missing, unexpected, and changed records.
- **Pipeline Logging:** Tracks pipeline execution status, timestamps, and errors.
- **Performance Monitoring:** Measures pipeline execution time.

### Dashboard & Monitoring
- **Interactive Dashboard:** Built with Streamlit and Plotly.
- **Data Quality Dashboard:** Displays quality metrics and validation results.
- **Reconciliation Monitoring:** Presents payment and delivery exceptions.
- **Pipeline History:** Tracks previous execution results.
- **Performance Analytics:** Displays pipeline performance information.
- **Investigation Tools:** Supports issue investigation and quality scenario analysis.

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
├── database/
│   └── schema.sql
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
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.13
- PostgreSQL
- Git
- Visual Studio Code (recommended)
- pgAdmin 4 (optional)

### 1. Clone the repository

```bash
git clone https://github.com/bapanapallisrinadh-stack/SYNCFLOW.git
cd SYNCFLOW
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 5. ### 5. Configure PostgreSQL

SYNCFLOW uses PostgreSQL to store source datasets, reconciliation results, and pipeline execution history.

**Step 1: Create the database**

Open pgAdmin 4 and create a database named:

```sql
syncflow_db
```

**Step 2: Configure environment variables**

Create a `.env` file in the project root using `.env.example` as a template.

Configure your PostgreSQL connection:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=syncflow_db
DB_USER=postgres
DB_PASSWORD=your_password_here
```

Replace the placeholder password with your local PostgreSQL password. Never commit `.env` to GitHub.

**Step 3: Initialize the database schema**

1. Open pgAdmin 4.
2. Select the `syncflow_db` database.
3. Open Query Tool.
4. Open the project's `database/schema.sql` file.
5. Execute the SQL script.

The schema creates the required tables and indexes:

- `orders`
- `payments`
- `deliveries`
- `reconciliation_results`
- `pipeline_runs`

**Step 4: Run the pipeline**

From the project root, execute:

```bash
python main.py
```

SYNCFLOW will process the input datasets, perform data quality checks and reconciliation, load validated records into PostgreSQL, and record pipeline execution details.



### 6. Configure environment variables

Copy `.env.example` and create a new file named `.env` in the project root.

Configure your local database credentials:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=syncflow_db
DB_USER=postgres
DB_PASSWORD=your_password_here
```

Replace the password placeholder with your local PostgreSQL password.

**Security:** Never upload `.env` to GitHub. The repository includes `.env.example` as a configuration template.

### 7. Initialize database tables

Create the required PostgreSQL tables before running the pipeline.

The database must contain these tables:

- `orders`
- `payments`
- `deliveries`
- `reconciliation_results`
- `pipeline_runs`

Use the project's database schema definitions to initialize these tables. Do not run the pipeline until the required tables exist.

### 8. Run the complete pipeline

```powershell
python main.py
```

The pipeline performs:

1. Data ingestion
2. Data cleaning
3. Payment reconciliation
4. Delivery reconciliation
5. Pipeline summary generation
6. PostgreSQL database loading
7. Data quality reporting
8. Record-level database validation
9. Pipeline execution logging

### 9. Launch the dashboard

```powershell
python -m streamlit run dashboard.py
```

The Streamlit dashboard provides interactive monitoring and analysis of the pipeline.

### 10. Run automated tests

```powershell
python -m pytest -v
```

**Latest verified test result: 19 passed.**

## Dashboard Modules

The SYNCFLOW dashboard includes 14 modules:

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

## Future Enhancements

- Automated pipeline scheduling
- GitHub Actions continuous integration
- Expanded integration and end-to-end testing
- Configurable data quality rules
- Improved deployment and monitoring
- Dashboard screenshots and architecture documentation

## Author

Developed as a practical Data Engineering portfolio project.
**GitHub Repository:**
https://github.com/bapanapallisrinadh-stack/SYNCFLOW