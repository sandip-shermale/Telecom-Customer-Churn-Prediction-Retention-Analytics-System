# Telecom Customer Churn EDA Business Insights

## Dataset Overview

- Records analyzed: 7,043
- Columns available: 37
- Overall churn rate: 26.54%
- Missing values remaining after cleaning: 0
- Duplicate rows remaining after cleaning: 0
- Business insight: This overview confirms whether the cleaned dataset is ready for dashboarding and modeling. A high churn rate signals urgent retention focus.

## Customer Churn Distribution

- Visualization purpose: Shows the balance between retained and churned customers.
- Business insight: The churn rate is 26.54%. This is the headline retention risk metric. If churned customers form a large share, the business should prioritize proactive retention campaigns and root-cause analysis.

## Churn Rate by Contract Type

- Visualization purpose: Compares churn risk across monthly, one-year, and two-year contracts.
- Business insight: Month-to-month (42.71%) customers show the highest churn risk. Shorter contract customers usually need onboarding support, loyalty offers, and early-life engagement before they leave.

## Churn Rate by Payment Method

- Visualization purpose: Identifies payment channels linked with higher churn.
- Business insight: Electronic check (45.29%) customers have the highest churn rate. This can indicate billing friction, low commitment, or customer segments that need payment experience improvements.

## Tenure Distribution by Churn

- Visualization purpose: Shows whether customers leave early or after a long relationship.
- Business insight: Median tenure is 10.0 months for churned customers and 38.0 months for retained customers. Lower churned tenure suggests the first months are critical for retention.

## Monthly Charges by Churn

- Visualization purpose: Compares the monthly bill amount of retained and churned customers.
- Business insight: Average monthly charges are 74.44 for churned customers and 61.27 for retained customers. If churned customers pay more, pricing or perceived value should be reviewed.

## Total Charges by Churn

- Visualization purpose: Highlights lifetime value differences between churned and retained customers.
- Business insight: Average total charges are 1531.80 for churned customers and 2552.88 for retained customers. Lower total charges among churned customers often means churn happens before full customer value is realized.

## Churn Rate by Internet Service

- Visualization purpose: Shows whether service type is associated with churn risk.
- Business insight: Fiber optic (41.89%) customers show the highest churn risk. This may point to service quality, price sensitivity, or competition in a specific internet service segment.

## Churn Rate by Support and Security Services

- Visualization purpose: Compares churn among customers with and without support/security add-ons.
- Business insight: Customers without support or security services often show higher churn. Bundling support, security, and customer education can improve perceived value and trust.

## Churn Rate by Senior Citizen Status

- Visualization purpose: Checks whether age-related segment differences affect churn.
- Business insight: If senior citizens churn at a higher rate, retention actions should include simpler plan communication, assisted support, and service reliability messaging.

## Correlation Heatmap of Numeric Features

- Visualization purpose: Reveals relationships between numeric variables used in analytics and modeling.
- Business insight: Strong correlations help identify redundant features and business relationships. For example, tenure and total charges are usually linked because long-term customers naturally accumulate more billing value.

## Outlier Count by Numeric Feature

- Visualization purpose: Shows which numeric fields contain unusual values after cleaning.
- Business insight: monthly_to_total_charge_ratio_is_outlier has the most outlier flags. These cases should be reviewed because extreme billing or tenure values can represent high-risk customers, data entry issues, or valuable enterprise-like accounts.