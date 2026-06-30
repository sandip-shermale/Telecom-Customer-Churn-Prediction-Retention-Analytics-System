# Power BI Dashboard Design Specification

## Dashboard Title

Telecom Customer Churn Prediction & Retention Analytics System

## Dashboard Pages

1. Executive Summary
2. Customer Analysis
3. Churn Analysis
4. Revenue Analysis
5. Retention Dashboard

## Shared Design Standards

- Canvas size: 16:9 widescreen
- Theme file: `powerbi/theme/telecom_churn_theme.json`
- Navigation: top tab navigation or left-side page buttons
- Global slicers: Contract Type, Internet Service, Payment Method, Tenure Band, Risk Band
- Page header: page title, last refresh date, and active filter summary

## Page 1: Executive Summary

Purpose: Give management a fast view of churn health, revenue exposure, and retention priorities.

KPI cards:

- Total Customers
- Churned Customers
- Churn Rate %
- Retention Rate %
- Monthly Recurring Revenue
- Revenue at Risk
- High-Risk Customers
- Average Churn Probability

Visuals and insights:

- Churn Status Donut Chart: Shows retained vs churned customer base.
- Churn Rate by Contract Type: Identifies contract groups with the highest churn.
- Revenue at Risk by Risk Band: Shows financial exposure from high-risk customers.
- Monthly Charges vs Churn Probability Scatter Plot: Highlights high-value customers likely to churn.
- Top Retention Priority Table: Gives the retention team an actionable calling list.

## Page 2: Customer Analysis

Purpose: Understand customer base structure and important customer segments.

KPI cards:

- Total Customers
- Average Tenure
- New Customers
- Long-Term Customers
- Senior Citizen Customers
- Customers with Dependents

Visuals and insights:

- Customers by Tenure Band: Shows whether customers are mostly new, developing, or loyal.
- Customer Distribution by Contract Type: Shows customer commitment level.
- Customers by Internet Service: Identifies dominant product categories.
- Family Segment Matrix: Compares churn across partner/dependent household types.
- Service Adoption Score Distribution: Shows depth of customer engagement.

## Page 3: Churn Analysis

Purpose: Identify why customers churn and which groups are most vulnerable.

KPI cards:

- Churn Rate %
- Churned Customers
- Average Tenure of Churned Customers
- Average Monthly Charges of Churned Customers
- Highest Churn Segment

Visuals and insights:

- Churn Rate by Tenure Band: Reveals whether churn happens early in the lifecycle.
- Churn Rate by Payment Method: Identifies payment channels linked to higher churn.
- Churn Rate by Internet Service: Shows service categories requiring quality or pricing review.
- Monthly Charges by Churn Status: Tests whether expensive plans are connected with churn.
- Churn Drivers Matrix: Isolates high-risk combinations of contract, support, and security services.

## Page 4: Revenue Analysis

Purpose: Measure churn's financial impact and identify valuable customer segments.

KPI cards:

- Monthly Recurring Revenue
- Total Lifetime Revenue
- Revenue Lost from Churn
- Revenue at Risk
- Average Revenue per Customer
- High-Value Customers

Visuals and insights:

- Monthly Revenue by Contract Type: Shows which contracts drive revenue and churn loss.
- Revenue at Risk by Risk Band: Prioritizes retention by financial exposure.
- Total Charges by Tenure Band: Shows lifetime value growth across tenure.
- Monthly Charges by Internet Service: Compares revenue contribution by service category.
- High-Value Churn Risk Table: Identifies customers deserving immediate retention investment.

## Page 5: Retention Dashboard

Purpose: Turn churn prediction into retention action.

KPI cards:

- High-Risk Customers
- Critical-Risk Customers
- Revenue at Risk
- Planned Retention Actions
- Accepted Offers
- Offer Acceptance Rate %

Visuals and insights:

- Customers by Risk Band Funnel: Shows retention workload by risk severity.
- Recommended Action by Risk Band: Guides retention team planning.
- Retention Campaign Performance: Shows which actions are most effective.
- Offer Value vs Revenue at Risk Scatter Plot: Compares retention cost against protected revenue.
- Retention Action Queue Table: Provides a practical action list for agents.

## Recommended Story Flow

1. Executive Summary: What is happening?
2. Customer Analysis: Who are the customers?
3. Churn Analysis: Why are customers leaving?
4. Revenue Analysis: What is the financial impact?
5. Retention Dashboard: What should the business do next?
