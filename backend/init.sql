-- ==============================================
-- Kemiwatt Microgrid AI Module Database Schema
-- ==============================================

-- Drop old tables if exist
DROP TABLE IF EXISTS energy_data CASCADE;
DROP TABLE IF EXISTS anomalies CASCADE;
DROP TABLE IF EXISTS optimization_results CASCADE;
DROP TABLE IF EXISTS reports CASCADE;

-- ==========================
--  ENERGY DATA INGEST TABLE
-- ==========================
CREATE TABLE energy_data (
    id SERIAL PRIMARY KEY,
    timestamp TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    source VARCHAR(50) NOT NULL,
    voltage DECIMAL(10,2),
    current DECIMAL(10,2),
    power DECIMAL(10,2),
    temperature DECIMAL(10,2),
    frequency DECIMAL(10,2),
    metadata JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ==========================
--  ANOMALY DETECTION TABLE
-- ==========================
CREATE TABLE anomalies (
    id SERIAL PRIMARY KEY,
    detected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    anomaly_type VARCHAR(100),
    severity VARCHAR(20),
    description TEXT,
    source_id INT REFERENCES energy_data(id) ON DELETE CASCADE,
    resolved BOOLEAN DEFAULT FALSE
);

-- ==========================
--  OPTIMIZATION RESULTS TABLE
-- ==========================
CREATE TABLE optimization_results (
    id SERIAL PRIMARY KEY,
    strategy_name VARCHAR(100),
    parameter_set JSONB,
    performance_gain DECIMAL(10,2),
    run_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ==========================
--  REPORTS TABLE
-- ==========================
CREATE TABLE reports (
    id SERIAL PRIMARY KEY,
    generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    report_type VARCHAR(50),
    summary TEXT,
    insights JSONB,
    attached_file VARCHAR(255)
);
