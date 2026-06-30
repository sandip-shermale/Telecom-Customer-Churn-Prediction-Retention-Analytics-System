-- MySQL schema for Telecom Customer Churn Prediction & Retention Analytics System
-- Target database: MySQL 8+

CREATE DATABASE IF NOT EXISTS telecom_churn_analytics;
USE telecom_churn_analytics;

DROP TABLE IF EXISTS retention_actions;
DROP TABLE IF EXISTS churn_predictions;
DROP TABLE IF EXISTS customer_billing;
DROP TABLE IF EXISTS customer_services;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    customer_id VARCHAR(50) NOT NULL,
    gender ENUM('Male', 'Female', 'Other', 'Unknown') DEFAULT 'Unknown',
    senior_citizen TINYINT(1) NOT NULL DEFAULT 0,
    partner TINYINT(1) NOT NULL DEFAULT 0,
    dependents TINYINT(1) NOT NULL DEFAULT 0,
    tenure_months INT NOT NULL DEFAULT 0,
    contract_type ENUM('Month-to-month', 'One year', 'Two year', 'Unknown') DEFAULT 'Unknown',
    payment_method VARCHAR(100) DEFAULT 'Unknown',
    paperless_billing TINYINT(1) NOT NULL DEFAULT 0,
    churn TINYINT(1) NOT NULL DEFAULT 0,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (customer_id),
    INDEX idx_customers_churn (churn),
    INDEX idx_customers_contract (contract_type),
    INDEX idx_customers_tenure (tenure_months),
    INDEX idx_customers_payment_method (payment_method)
);

CREATE TABLE customer_services (
    service_id BIGINT NOT NULL AUTO_INCREMENT,
    customer_id VARCHAR(50) NOT NULL,
    phone_service TINYINT(1) NOT NULL DEFAULT 0,
    multiple_lines VARCHAR(50) DEFAULT 'Unknown',
    internet_service ENUM('DSL', 'Fiber optic', 'No', 'Unknown') DEFAULT 'Unknown',
    online_security VARCHAR(50) DEFAULT 'Unknown',
    online_backup VARCHAR(50) DEFAULT 'Unknown',
    device_protection VARCHAR(50) DEFAULT 'Unknown',
    tech_support VARCHAR(50) DEFAULT 'Unknown',
    streaming_tv VARCHAR(50) DEFAULT 'Unknown',
    streaming_movies VARCHAR(50) DEFAULT 'Unknown',
    PRIMARY KEY (service_id),
    UNIQUE KEY uq_customer_services_customer (customer_id),
    CONSTRAINT fk_services_customer
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        ON DELETE CASCADE ON UPDATE CASCADE,
    INDEX idx_services_internet (internet_service),
    INDEX idx_services_support (tech_support),
    INDEX idx_services_security (online_security)
);

CREATE TABLE customer_billing (
    billing_id BIGINT NOT NULL AUTO_INCREMENT,
    customer_id VARCHAR(50) NOT NULL,
    monthly_charges DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    total_charges DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    avg_monthly_value DECIMAL(10,2)
        GENERATED ALWAYS AS (
            CASE
                WHEN total_charges > 0 AND monthly_charges > 0 THEN monthly_charges
                ELSE 0
            END
        ) STORED,
    PRIMARY KEY (billing_id),
    UNIQUE KEY uq_customer_billing_customer (customer_id),
    CONSTRAINT fk_billing_customer
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        ON DELETE CASCADE ON UPDATE CASCADE,
    INDEX idx_billing_monthly_charges (monthly_charges),
    INDEX idx_billing_total_charges (total_charges)
);

CREATE TABLE churn_predictions (
    prediction_id BIGINT NOT NULL AUTO_INCREMENT,
    customer_id VARCHAR(50) NOT NULL,
    model_name VARCHAR(100) NOT NULL,
    churn_probability DECIMAL(6,5) NOT NULL,
    risk_band ENUM('Low', 'Medium', 'High', 'Critical') NOT NULL,
    prediction_date DATE NOT NULL DEFAULT (CURRENT_DATE),
    PRIMARY KEY (prediction_id),
    CONSTRAINT fk_predictions_customer
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        ON DELETE CASCADE ON UPDATE CASCADE,
    INDEX idx_predictions_risk_band (risk_band),
    INDEX idx_predictions_probability (churn_probability),
    INDEX idx_predictions_date (prediction_date)
);

CREATE TABLE retention_actions (
    action_id BIGINT NOT NULL AUTO_INCREMENT,
    customer_id VARCHAR(50) NOT NULL,
    action_type VARCHAR(100) NOT NULL,
    offer_value DECIMAL(10,2) DEFAULT 0.00,
    action_status ENUM('Planned', 'Offered', 'Accepted', 'Rejected', 'Completed') DEFAULT 'Planned',
    action_date DATE NOT NULL DEFAULT (CURRENT_DATE),
    notes VARCHAR(500),
    PRIMARY KEY (action_id),
    CONSTRAINT fk_retention_customer
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        ON DELETE CASCADE ON UPDATE CASCADE,
    INDEX idx_retention_status (action_status),
    INDEX idx_retention_action_type (action_type),
    INDEX idx_retention_date (action_date)
);
