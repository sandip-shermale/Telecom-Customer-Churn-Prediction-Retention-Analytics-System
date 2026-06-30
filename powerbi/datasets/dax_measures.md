# Power BI DAX Measures

## Core Customer Measures

```DAX
Total Customers = DISTINCTCOUNT(customers[customer_id])

Churned Customers = CALCULATE([Total Customers], customers[churn] = 1)

Retained Customers = CALCULATE([Total Customers], customers[churn] = 0)

Churn Rate % = DIVIDE([Churned Customers], [Total Customers], 0)

Retention Rate % = DIVIDE([Retained Customers], [Total Customers], 0)

Average Tenure = AVERAGE(customers[tenure_months])

New Customers = CALCULATE([Total Customers], customers[tenure_months] <= 6)

Long-Term Customers = CALCULATE([Total Customers], customers[tenure_months] >= 48)

Senior Citizen Customers = CALCULATE([Total Customers], customers[senior_citizen] = 1)

Customers with Dependents = CALCULATE([Total Customers], customers[dependents] = 1)
```

## Revenue Measures

```DAX
Monthly Recurring Revenue = SUM(customer_billing[monthly_charges])

Total Lifetime Revenue = SUM(customer_billing[total_charges])

Average Revenue per Customer = DIVIDE([Monthly Recurring Revenue], [Total Customers], 0)

Revenue Lost from Churn =
CALCULATE(
    SUM(customer_billing[monthly_charges]),
    customers[churn] = 1
)

Annual Revenue Lost from Churn = [Revenue Lost from Churn] * 12

Revenue at Risk =
CALCULATE(
    SUM(customer_billing[monthly_charges]),
    churn_predictions[risk_band] IN {"High", "Critical"}
)

Annual Revenue at Risk = [Revenue at Risk] * 12

High-Value Customers =
CALCULATE(
    [Total Customers],
    customer_billing[monthly_charges] >= 80
)
```

## Prediction and Retention Measures

```DAX
Average Churn Probability = AVERAGE(churn_predictions[churn_probability])

High-Risk Customers =
CALCULATE(
    DISTINCTCOUNT(churn_predictions[customer_id]),
    churn_predictions[risk_band] = "High"
)

Critical-Risk Customers =
CALCULATE(
    DISTINCTCOUNT(churn_predictions[customer_id]),
    churn_predictions[risk_band] = "Critical"
)

Customers at Risk =
CALCULATE(
    DISTINCTCOUNT(churn_predictions[customer_id]),
    churn_predictions[risk_band] IN {"High", "Critical"}
)

Total Retention Actions = COUNTROWS(retention_actions)

Planned Retention Actions =
CALCULATE(
    [Total Retention Actions],
    retention_actions[action_status] IN {"Planned", "Offered"}
)

Accepted Offers =
CALCULATE(
    [Total Retention Actions],
    retention_actions[action_status] = "Accepted"
)

Offer Acceptance Rate % = DIVIDE([Accepted Offers], [Total Retention Actions], 0)

Total Offer Value = SUM(retention_actions[offer_value])
```

## Calculated Columns

```DAX
Churn Status =
IF(customers[churn] = 1, "Churned", "Retained")

Tenure Band =
SWITCH(
    TRUE(),
    customers[tenure_months] <= 12, "0-12 months",
    customers[tenure_months] <= 24, "13-24 months",
    customers[tenure_months] <= 48, "25-48 months",
    customers[tenure_months] <= 60, "49-60 months",
    "60+ months"
)

Customer Lifecycle =
SWITCH(
    TRUE(),
    customers[tenure_months] <= 6, "New",
    customers[tenure_months] <= 24, "Developing",
    customers[tenure_months] <= 48, "Loyal",
    "Highly Loyal"
)

Recommended Action =
SWITCH(
    TRUE(),
    churn_predictions[risk_band] = "Critical", "Priority call + discount",
    churn_predictions[risk_band] = "High", "Retention offer",
    churn_predictions[risk_band] = "Medium", "Service check-in",
    "Standard engagement"
)
```
