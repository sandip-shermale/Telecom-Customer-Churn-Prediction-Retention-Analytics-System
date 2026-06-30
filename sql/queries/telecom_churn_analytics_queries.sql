-- 30 professional MySQL queries for telecom churn analysis,
-- customer segmentation, revenue analysis, and retention strategy.
-- Database: telecom_churn_analytics

USE telecom_churn_analytics;

-- ============================================================
-- A. Churn Analysis
-- ============================================================

-- 01. Overall churn rate
SELECT
    COUNT(*) AS total_customers,
    SUM(churn) AS churned_customers,
    ROUND(SUM(churn) * 100.0 / COUNT(*), 2) AS churn_rate_percent
FROM customers;

-- 02. Churn rate by contract type
SELECT
    contract_type,
    COUNT(*) AS total_customers,
    SUM(churn) AS churned_customers,
    ROUND(SUM(churn) * 100.0 / COUNT(*), 2) AS churn_rate_percent
FROM customers
GROUP BY contract_type
ORDER BY churn_rate_percent DESC;

-- 03. Churn rate by payment method
SELECT
    payment_method,
    COUNT(*) AS total_customers,
    SUM(churn) AS churned_customers,
    ROUND(SUM(churn) * 100.0 / COUNT(*), 2) AS churn_rate_percent
FROM customers
GROUP BY payment_method
ORDER BY churn_rate_percent DESC;

-- 04. Churn rate by tenure band
SELECT
    CASE
        WHEN tenure_months <= 12 THEN '0-12 months'
        WHEN tenure_months <= 24 THEN '13-24 months'
        WHEN tenure_months <= 48 THEN '25-48 months'
        WHEN tenure_months <= 60 THEN '49-60 months'
        ELSE '60+ months'
    END AS tenure_band,
    COUNT(*) AS total_customers,
    SUM(churn) AS churned_customers,
    ROUND(SUM(churn) * 100.0 / COUNT(*), 2) AS churn_rate_percent
FROM customers
GROUP BY tenure_band
ORDER BY MIN(tenure_months);

-- 05. Churn rate by internet service type
SELECT
    s.internet_service,
    COUNT(*) AS total_customers,
    SUM(c.churn) AS churned_customers,
    ROUND(SUM(c.churn) * 100.0 / COUNT(*), 2) AS churn_rate_percent
FROM customers c
JOIN customer_services s ON c.customer_id = s.customer_id
GROUP BY s.internet_service
ORDER BY churn_rate_percent DESC;

-- 06. Churn rate by senior citizen status
SELECT
    CASE WHEN senior_citizen = 1 THEN 'Senior Citizen' ELSE 'Non-Senior Citizen' END AS age_segment,
    COUNT(*) AS total_customers,
    SUM(churn) AS churned_customers,
    ROUND(SUM(churn) * 100.0 / COUNT(*), 2) AS churn_rate_percent
FROM customers
GROUP BY senior_citizen
ORDER BY churn_rate_percent DESC;

-- 07. Churn rate by support availability
SELECT
    s.tech_support,
    COUNT(*) AS total_customers,
    SUM(c.churn) AS churned_customers,
    ROUND(SUM(c.churn) * 100.0 / COUNT(*), 2) AS churn_rate_percent
FROM customers c
JOIN customer_services s ON c.customer_id = s.customer_id
GROUP BY s.tech_support
ORDER BY churn_rate_percent DESC;

-- 08. Churn rate by online security availability
SELECT
    s.online_security,
    COUNT(*) AS total_customers,
    SUM(c.churn) AS churned_customers,
    ROUND(SUM(c.churn) * 100.0 / COUNT(*), 2) AS churn_rate_percent
FROM customers c
JOIN customer_services s ON c.customer_id = s.customer_id
GROUP BY s.online_security
ORDER BY churn_rate_percent DESC;

-- ============================================================
-- B. Customer Segmentation
-- ============================================================

-- 09. Customer count by contract and tenure segment
SELECT
    contract_type,
    CASE
        WHEN tenure_months <= 12 THEN 'New'
        WHEN tenure_months <= 36 THEN 'Developing'
        WHEN tenure_months <= 60 THEN 'Loyal'
        ELSE 'Highly Loyal'
    END AS tenure_segment,
    COUNT(*) AS customer_count
FROM customers
GROUP BY contract_type, tenure_segment
ORDER BY contract_type, customer_count DESC;

-- 10. High-value customer segment
WITH billing_quartiles AS (
    SELECT
        customer_id,
        monthly_charges,
        total_charges,
        NTILE(4) OVER (ORDER BY total_charges DESC) AS revenue_quartile
    FROM customer_billing
)
SELECT
    c.customer_id,
    c.contract_type,
    c.tenure_months,
    bq.monthly_charges,
    bq.total_charges,
    c.churn
FROM customers c
JOIN billing_quartiles bq ON c.customer_id = bq.customer_id
WHERE bq.revenue_quartile = 1
ORDER BY bq.total_charges DESC;

-- 11. Low-tenure high-risk customers
SELECT
    c.customer_id,
    c.tenure_months,
    c.contract_type,
    c.payment_method,
    b.monthly_charges,
    c.churn
FROM customers c
JOIN customer_billing b ON c.customer_id = b.customer_id
WHERE c.tenure_months <= 12
  AND c.contract_type = 'Month-to-month'
ORDER BY b.monthly_charges DESC;

-- 12. Family customer segmentation
SELECT
    CASE
        WHEN partner = 1 AND dependents = 1 THEN 'Partner with Dependents'
        WHEN partner = 1 AND dependents = 0 THEN 'Partner without Dependents'
        WHEN partner = 0 AND dependents = 1 THEN 'Single with Dependents'
        ELSE 'Single without Dependents'
    END AS family_segment,
    COUNT(*) AS total_customers,
    ROUND(AVG(churn) * 100, 2) AS churn_rate_percent
FROM customers
GROUP BY family_segment
ORDER BY churn_rate_percent DESC;

-- 13. Service adoption score by customer
SELECT
    c.customer_id,
    c.churn,
    (
        CASE WHEN s.phone_service = 1 THEN 1 ELSE 0 END +
        CASE WHEN s.multiple_lines = 'Yes' THEN 1 ELSE 0 END +
        CASE WHEN s.internet_service IN ('DSL', 'Fiber optic') THEN 1 ELSE 0 END +
        CASE WHEN s.online_security = 'Yes' THEN 1 ELSE 0 END +
        CASE WHEN s.online_backup = 'Yes' THEN 1 ELSE 0 END +
        CASE WHEN s.device_protection = 'Yes' THEN 1 ELSE 0 END +
        CASE WHEN s.tech_support = 'Yes' THEN 1 ELSE 0 END +
        CASE WHEN s.streaming_tv = 'Yes' THEN 1 ELSE 0 END +
        CASE WHEN s.streaming_movies = 'Yes' THEN 1 ELSE 0 END
    ) AS service_adoption_score
FROM customers c
JOIN customer_services s ON c.customer_id = s.customer_id
ORDER BY service_adoption_score DESC;

-- 14. Churn by service adoption score
WITH service_scores AS (
    SELECT
        c.customer_id,
        c.churn,
        (
            CASE WHEN s.phone_service = 1 THEN 1 ELSE 0 END +
            CASE WHEN s.multiple_lines = 'Yes' THEN 1 ELSE 0 END +
            CASE WHEN s.internet_service IN ('DSL', 'Fiber optic') THEN 1 ELSE 0 END +
            CASE WHEN s.online_security = 'Yes' THEN 1 ELSE 0 END +
            CASE WHEN s.online_backup = 'Yes' THEN 1 ELSE 0 END +
            CASE WHEN s.device_protection = 'Yes' THEN 1 ELSE 0 END +
            CASE WHEN s.tech_support = 'Yes' THEN 1 ELSE 0 END +
            CASE WHEN s.streaming_tv = 'Yes' THEN 1 ELSE 0 END +
            CASE WHEN s.streaming_movies = 'Yes' THEN 1 ELSE 0 END
        ) AS service_adoption_score
    FROM customers c
    JOIN customer_services s ON c.customer_id = s.customer_id
)
SELECT
    service_adoption_score,
    COUNT(*) AS total_customers,
    ROUND(AVG(churn) * 100, 2) AS churn_rate_percent
FROM service_scores
GROUP BY service_adoption_score
ORDER BY service_adoption_score;

-- 15. Customer segment summary for dashboarding
SELECT
    c.contract_type,
    s.internet_service,
    CASE WHEN b.monthly_charges >= 80 THEN 'Premium' ELSE 'Standard' END AS billing_segment,
    COUNT(*) AS total_customers,
    ROUND(AVG(c.churn) * 100, 2) AS churn_rate_percent,
    ROUND(AVG(b.monthly_charges), 2) AS avg_monthly_charges
FROM customers c
JOIN customer_services s ON c.customer_id = s.customer_id
JOIN customer_billing b ON c.customer_id = b.customer_id
GROUP BY c.contract_type, s.internet_service, billing_segment
ORDER BY churn_rate_percent DESC;

-- ============================================================
-- C. Revenue Analysis
-- ============================================================

-- 16. Monthly recurring revenue by churn status
SELECT
    CASE WHEN c.churn = 1 THEN 'Churned' ELSE 'Retained' END AS customer_status,
    COUNT(*) AS customers,
    ROUND(SUM(b.monthly_charges), 2) AS monthly_recurring_revenue,
    ROUND(AVG(b.monthly_charges), 2) AS avg_monthly_charge
FROM customers c
JOIN customer_billing b ON c.customer_id = b.customer_id
GROUP BY c.churn;

-- 17. Estimated monthly revenue lost due to churn
SELECT
    ROUND(SUM(b.monthly_charges), 2) AS estimated_monthly_revenue_lost,
    ROUND(SUM(b.monthly_charges) * 12, 2) AS estimated_annual_revenue_lost
FROM customers c
JOIN customer_billing b ON c.customer_id = b.customer_id
WHERE c.churn = 1;

-- 18. Revenue by contract type
SELECT
    c.contract_type,
    COUNT(*) AS total_customers,
    ROUND(SUM(b.monthly_charges), 2) AS monthly_revenue,
    ROUND(SUM(b.total_charges), 2) AS lifetime_revenue,
    ROUND(AVG(b.monthly_charges), 2) AS avg_monthly_charge
FROM customers c
JOIN customer_billing b ON c.customer_id = b.customer_id
GROUP BY c.contract_type
ORDER BY monthly_revenue DESC;

-- 19. Revenue concentration by top 10 percent customers
WITH ranked_customers AS (
    SELECT
        customer_id,
        total_charges,
        NTILE(10) OVER (ORDER BY total_charges DESC) AS revenue_decile
    FROM customer_billing
)
SELECT
    revenue_decile,
    COUNT(*) AS customer_count,
    ROUND(SUM(total_charges), 2) AS total_revenue
FROM ranked_customers
GROUP BY revenue_decile
ORDER BY revenue_decile;

-- 20. Average revenue by internet service
SELECT
    s.internet_service,
    COUNT(*) AS total_customers,
    ROUND(SUM(b.monthly_charges), 2) AS monthly_revenue,
    ROUND(AVG(b.monthly_charges), 2) AS avg_monthly_charge,
    ROUND(AVG(c.churn) * 100, 2) AS churn_rate_percent
FROM customers c
JOIN customer_services s ON c.customer_id = s.customer_id
JOIN customer_billing b ON c.customer_id = b.customer_id
GROUP BY s.internet_service
ORDER BY monthly_revenue DESC;

-- 21. Revenue at risk from high-probability churn predictions
SELECT
    p.risk_band,
    COUNT(*) AS customers_at_risk,
    ROUND(SUM(b.monthly_charges), 2) AS monthly_revenue_at_risk,
    ROUND(SUM(b.monthly_charges) * 12, 2) AS annual_revenue_at_risk
FROM churn_predictions p
JOIN customer_billing b ON p.customer_id = b.customer_id
WHERE p.risk_band IN ('High', 'Critical')
GROUP BY p.risk_band
ORDER BY annual_revenue_at_risk DESC;

-- 22. Average customer lifetime revenue by tenure band
SELECT
    CASE
        WHEN c.tenure_months <= 12 THEN '0-12 months'
        WHEN c.tenure_months <= 24 THEN '13-24 months'
        WHEN c.tenure_months <= 48 THEN '25-48 months'
        WHEN c.tenure_months <= 60 THEN '49-60 months'
        ELSE '60+ months'
    END AS tenure_band,
    COUNT(*) AS customer_count,
    ROUND(AVG(b.total_charges), 2) AS avg_lifetime_revenue,
    ROUND(SUM(b.total_charges), 2) AS total_lifetime_revenue
FROM customers c
JOIN customer_billing b ON c.customer_id = b.customer_id
GROUP BY tenure_band
ORDER BY MIN(c.tenure_months);

-- ============================================================
-- D. Retention Strategy
-- ============================================================

-- 23. Prioritized retention list for high-risk high-value customers
SELECT
    c.customer_id,
    p.churn_probability,
    p.risk_band,
    c.contract_type,
    c.tenure_months,
    b.monthly_charges,
    b.total_charges
FROM churn_predictions p
JOIN customers c ON p.customer_id = c.customer_id
JOIN customer_billing b ON c.customer_id = b.customer_id
WHERE p.risk_band IN ('High', 'Critical')
  AND b.monthly_charges >= 70
ORDER BY p.churn_probability DESC, b.monthly_charges DESC;

-- 24. Recommended retention action by risk and value
SELECT
    c.customer_id,
    p.risk_band,
    b.monthly_charges,
    c.contract_type,
    CASE
        WHEN p.risk_band = 'Critical' AND b.monthly_charges >= 80 THEN 'Priority call + premium discount'
        WHEN p.risk_band = 'High' AND c.contract_type = 'Month-to-month' THEN 'Contract upgrade incentive'
        WHEN p.risk_band = 'High' THEN 'Targeted loyalty offer'
        WHEN p.risk_band = 'Medium' THEN 'Service satisfaction check'
        ELSE 'Standard engagement'
    END AS recommended_action
FROM churn_predictions p
JOIN customers c ON p.customer_id = c.customer_id
JOIN customer_billing b ON c.customer_id = b.customer_id
ORDER BY p.churn_probability DESC;

-- 25. Customers missing support services and likely to churn
SELECT
    c.customer_id,
    c.contract_type,
    s.internet_service,
    s.tech_support,
    s.online_security,
    p.churn_probability,
    p.risk_band
FROM customers c
JOIN customer_services s ON c.customer_id = s.customer_id
JOIN churn_predictions p ON c.customer_id = p.customer_id
WHERE p.risk_band IN ('High', 'Critical')
  AND (s.tech_support <> 'Yes' OR s.online_security <> 'Yes')
ORDER BY p.churn_probability DESC;

-- 26. Retention campaign performance by action type
SELECT
    action_type,
    COUNT(*) AS total_actions,
    SUM(action_status = 'Accepted') AS accepted_actions,
    ROUND(SUM(action_status = 'Accepted') * 100.0 / COUNT(*), 2) AS acceptance_rate_percent,
    ROUND(SUM(offer_value), 2) AS total_offer_value
FROM retention_actions
GROUP BY action_type
ORDER BY acceptance_rate_percent DESC;

-- 27. Pending retention actions for high-risk customers
SELECT
    r.action_id,
    r.customer_id,
    r.action_type,
    r.action_status,
    r.action_date,
    p.risk_band,
    p.churn_probability
FROM retention_actions r
JOIN churn_predictions p ON r.customer_id = p.customer_id
WHERE r.action_status IN ('Planned', 'Offered')
  AND p.risk_band IN ('High', 'Critical')
ORDER BY p.churn_probability DESC, r.action_date ASC;

-- 28. Contract migration opportunity list
SELECT
    c.customer_id,
    c.tenure_months,
    c.contract_type,
    b.monthly_charges,
    p.churn_probability,
    p.risk_band
FROM customers c
JOIN customer_billing b ON c.customer_id = b.customer_id
LEFT JOIN churn_predictions p ON c.customer_id = p.customer_id
WHERE c.contract_type = 'Month-to-month'
  AND c.tenure_months >= 6
  AND c.churn = 0
ORDER BY COALESCE(p.churn_probability, 0) DESC, b.monthly_charges DESC;

-- 29. Customers suitable for upsell instead of discount
SELECT
    c.customer_id,
    c.tenure_months,
    b.monthly_charges,
    s.internet_service,
    s.online_backup,
    s.device_protection,
    s.streaming_tv,
    s.streaming_movies
FROM customers c
JOIN customer_billing b ON c.customer_id = b.customer_id
JOIN customer_services s ON c.customer_id = s.customer_id
LEFT JOIN churn_predictions p ON c.customer_id = p.customer_id
WHERE c.churn = 0
  AND c.tenure_months >= 24
  AND COALESCE(p.risk_band, 'Low') IN ('Low', 'Medium')
ORDER BY b.monthly_charges DESC;

-- 30. Retention strategy dashboard summary
SELECT
    p.risk_band,
    COUNT(*) AS customers,
    ROUND(AVG(p.churn_probability) * 100, 2) AS avg_churn_probability_percent,
    ROUND(SUM(b.monthly_charges), 2) AS monthly_revenue_exposure,
    ROUND(SUM(CASE WHEN r.action_status = 'Accepted' THEN 1 ELSE 0 END), 0) AS accepted_actions,
    ROUND(AVG(CASE WHEN r.offer_value > 0 THEN r.offer_value END), 2) AS avg_offer_value
FROM churn_predictions p
JOIN customer_billing b ON p.customer_id = b.customer_id
LEFT JOIN retention_actions r ON p.customer_id = r.customer_id
GROUP BY p.risk_band
ORDER BY FIELD(p.risk_band, 'Critical', 'High', 'Medium', 'Low');
