-- Dashboard-ready customer churn summary view for MySQL

USE telecom_churn_analytics;

CREATE OR REPLACE VIEW vw_customer_churn_summary AS
SELECT
    c.customer_id,
    c.gender,
    c.senior_citizen,
    c.partner,
    c.dependents,
    c.tenure_months,
    c.contract_type,
    c.payment_method,
    c.paperless_billing,
    c.churn,
    s.phone_service,
    s.multiple_lines,
    s.internet_service,
    s.online_security,
    s.online_backup,
    s.device_protection,
    s.tech_support,
    s.streaming_tv,
    s.streaming_movies,
    b.monthly_charges,
    b.total_charges,
    p.churn_probability,
    p.risk_band
FROM customers c
LEFT JOIN customer_services s ON c.customer_id = s.customer_id
LEFT JOIN customer_billing b ON c.customer_id = b.customer_id
LEFT JOIN churn_predictions p ON c.customer_id = p.customer_id;
