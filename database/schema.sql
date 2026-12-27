
-- SYNCFLOW Database Schema
-- Matches the verified PostgreSQL table structure.

CREATE TABLE IF NOT EXISTS orders (
    order_id VARCHAR(20) PRIMARY KEY,
    customer_id VARCHAR(20),
    product_id VARCHAR(20),
    order_date DATE,
    quantity INTEGER,
    unit_price NUMERIC(12, 2)
);

CREATE TABLE IF NOT EXISTS payments (
    payment_id VARCHAR(20) PRIMARY KEY,
    order_id VARCHAR(20),
    payment_date DATE,
    payment_amount NUMERIC(12, 2),
    payment_status VARCHAR(30)
);

CREATE TABLE IF NOT EXISTS deliveries (
    delivery_id VARCHAR(20) PRIMARY KEY,
    order_id VARCHAR(20),
    tracking_id VARCHAR(30),
    delivery_date DATE,
    delivery_status VARCHAR(30)
);

CREATE TABLE IF NOT EXISTS reconciliation_results (
    result_id SERIAL PRIMARY KEY,
    order_id VARCHAR(20),
    order_amount NUMERIC(12, 2),
    payment_amount NUMERIC(12, 2),
    reconciliation_status VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS pipeline_runs (
    run_id SERIAL PRIMARY KEY,
    pipeline_name VARCHAR(100),
    execution_status VARCHAR(30),
    records_processed INTEGER,
    started_at TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMP WITHOUT TIME ZONE,
    error_message TEXT,
    execution_time_seconds NUMERIC(10, 4)
);

-- Indexes for common lookups and history queries.

CREATE INDEX IF NOT EXISTS idx_payments_order_id
ON payments(order_id);

CREATE INDEX IF NOT EXISTS idx_deliveries_order_id
ON deliveries(order_id);

CREATE INDEX IF NOT EXISTS idx_reconciliation_order_id
ON reconciliation_results(order_id);

CREATE INDEX IF NOT EXISTS idx_pipeline_runs_started_at
ON pipeline_runs(started_at);
