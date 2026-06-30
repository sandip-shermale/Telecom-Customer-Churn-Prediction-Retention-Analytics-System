# Telecom Customer Churn Prediction & Retention Analytics System

## MCA Final-Year Project Report

**Project Title:** Telecom Customer Churn Prediction & Retention Analytics System  
**Domain:** Data Analytics, Machine Learning, Business Intelligence  
**Technologies Used:** Python, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, MySQL, Power BI  
**Dataset:** Telco Customer Churn Dataset  

---

# Certificate

This is to certify that the project titled **"Telecom Customer Churn Prediction & Retention Analytics System"** has been completed as an MCA final-year project. The project demonstrates the application of data cleaning, exploratory data analysis, machine learning, SQL analytics, and business intelligence dashboarding for solving a real-world telecom customer retention problem.

---

# Declaration

I hereby declare that this project report titled **"Telecom Customer Churn Prediction & Retention Analytics System"** is prepared as part of my MCA final-year project work. The project has been developed using Python-based data analytics, machine learning techniques, MySQL-based analytical queries, and Power BI dashboard design. The work presented in this report is based on the Telco Customer Churn dataset and is intended for academic and learning purposes.

---

# Acknowledgement

I would like to express my sincere gratitude to my faculty members, project guide, and institution for their support and guidance during the completion of this project. I also thank the open-source Python, data science, SQL, and business intelligence communities for providing powerful tools and libraries that helped in developing this system.

---

# Abstract

Customer churn is one of the most important business problems in the telecom industry. Churn occurs when customers stop using a telecom service provider and move to another provider. Since acquiring new customers is usually more expensive than retaining existing customers, telecom companies need analytical systems that can identify customers who are likely to churn and support timely retention actions.

This project, **Telecom Customer Churn Prediction & Retention Analytics System**, aims to solve this problem using data analytics, machine learning, SQL analysis, and Power BI dashboarding. The system uses the Telco Customer Churn dataset containing 7,043 customer records. The dataset includes customer demographic details, account information, service subscriptions, billing details, and churn labels.

The project workflow begins with data cleaning using Pandas and NumPy. Missing values are handled, duplicate records are checked, data types are corrected, and new features are engineered. Exploratory Data Analysis is performed using Matplotlib and Seaborn to understand customer churn behavior across tenure, contract type, payment method, internet service, support services, and revenue-related variables.

Three machine learning models are implemented and compared: Logistic Regression, Decision Tree, and Random Forest. The models are evaluated using accuracy, precision, recall, F1-score, and ROC-AUC. Random Forest achieved the best F1-score, making it the most suitable model for churn prediction in this project. The project also includes a MySQL schema and 30 professional SQL queries for churn analysis, customer segmentation, revenue analysis, and retention strategy. Finally, Power BI-ready datasets and dashboard preview pages are created for executive and operational decision-making.

The final system helps identify high-risk customers, estimate revenue at risk, analyze churn drivers, and recommend retention actions. This makes the project useful from both technical and business perspectives.

---

# Table of Contents

1. Introduction  
2. Problem Statement  
3. Objectives  
4. Scope of the Project  
5. System Requirements  
6. Dataset Description  
7. Proposed System  
8. System Architecture  
9. Methodology  
10. Data Cleaning and Preprocessing  
11. Exploratory Data Analysis  
12. Machine Learning Model Development  
13. Model Evaluation and Results  
14. SQL Database and Analytics  
15. Power BI Dashboard Design  
16. Retention Strategy  
17. Project Outputs  
18. Advantages and Limitations  
19. Future Scope  
20. Conclusion  
21. References  

---

# 1. Introduction

The telecom industry is highly competitive. Customers have many service providers to choose from, and switching from one provider to another has become easier. Because of this, telecom companies face a constant challenge in retaining existing customers. Customer churn directly affects revenue, customer lifetime value, and long-term business growth.

Customer churn prediction is the process of identifying customers who are likely to discontinue a service. By predicting churn early, telecom companies can take preventive actions such as offering discounts, improving service support, suggesting better plans, or contacting customers before they leave.

This project combines data analytics and machine learning to build an end-to-end churn prediction and retention analytics system. The project does not stop at model building. It also includes SQL-based business analysis and Power BI dashboard design so that technical results can be converted into business decisions.

The system helps answer important business questions such as:

- What percentage of customers are likely to churn?
- Which customer segments have the highest churn rate?
- Which contract types are most risky?
- How does tenure affect churn?
- Which services reduce or increase churn risk?
- How much revenue is at risk?
- Which customers should be targeted for retention campaigns?

---

# 2. Problem Statement

Telecom companies often lose customers due to poor service experience, high charges, lack of support, better offers from competitors, or flexible contract options. If churn is not detected early, the company loses both current revenue and future customer lifetime value.

The problem is to design and develop a system that can:

- Clean and process telecom customer data.
- Analyze customer churn behavior.
- Build machine learning models to predict churn.
- Compare multiple models and select the best one.
- Generate SQL-based business insights.
- Prepare dashboard-ready outputs for Power BI.
- Support customer retention strategy using churn risk and revenue impact.

---

# 3. Objectives

The main objectives of this project are:

- To study telecom customer churn using real customer data.
- To clean and preprocess the Telco Customer Churn dataset.
- To perform Exploratory Data Analysis and identify churn patterns.
- To train machine learning models for churn prediction.
- To compare Logistic Regression, Decision Tree, and Random Forest models.
- To evaluate models using accuracy, precision, recall, F1-score, and ROC-AUC.
- To design a MySQL schema for churn analytics.
- To create 30 SQL queries for churn, segmentation, revenue, and retention analysis.
- To design a professional Power BI dashboard structure.
- To generate retention-focused business insights.

---

# 4. Scope of the Project

The scope of this project includes:

- Customer data cleaning and preprocessing.
- Churn-focused feature engineering.
- EDA using charts and visual analysis.
- Machine learning model training and comparison.
- Churn probability and risk-band generation.
- SQL database schema and analytical queries.
- Power BI-ready CSV exports.
- Dashboard preview pages for business presentation.

The project is suitable for academic demonstration, interview presentation, and resume inclusion as an end-to-end data analytics and machine learning project.

---

# 5. System Requirements

## 5.1 Hardware Requirements

- Processor: Intel i3 or above
- RAM: Minimum 4 GB, recommended 8 GB
- Storage: Minimum 1 GB free space
- Display: Standard laptop or desktop display

## 5.2 Software Requirements

- Operating System: Windows 10 or Windows 11
- Python 3.10 or above
- MySQL 8+
- Power BI Desktop
- Code editor such as VS Code

## 5.3 Python Libraries

- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib

---

# 6. Dataset Description

The project uses the **Telco Customer Churn dataset**. The dataset contains customer information for a telecom service provider. It includes demographic details, service usage details, billing details, contract information, and churn status.

## 6.1 Dataset Summary

- Total records: 7,043
- Total columns after cleaning: 37
- Churned customers: 1,869
- Retained customers: 5,174
- Churn rate: 26.54%
- Missing values after cleaning: 0
- Duplicate rows after cleaning: 0

## 6.2 Important Columns

- `customerID`: Unique customer identifier
- `gender`: Customer gender
- `SeniorCitizen`: Whether the customer is a senior citizen
- `Partner`: Whether the customer has a partner
- `Dependents`: Whether the customer has dependents
- `tenure`: Number of months the customer has stayed with the company
- `PhoneService`: Whether the customer has phone service
- `InternetService`: Type of internet service
- `OnlineSecurity`: Online security service status
- `TechSupport`: Technical support service status
- `Contract`: Contract type
- `PaymentMethod`: Payment method used by the customer
- `MonthlyCharges`: Monthly billing amount
- `TotalCharges`: Total amount charged to the customer
- `Churn`: Target variable indicating whether the customer churned

---

# 7. Proposed System

The proposed system is an end-to-end churn prediction and retention analytics solution. It takes raw telecom customer data as input and produces cleaned data, visual insights, machine learning predictions, SQL analytics, and Power BI dashboard outputs.

The system is divided into the following modules:

- Data Collection Module
- Data Cleaning Module
- Exploratory Data Analysis Module
- Feature Engineering Module
- Machine Learning Module
- SQL Analytics Module
- Power BI Dashboard Module
- Retention Strategy Module

This modular structure makes the project easy to understand, maintain, and explain during an interview or academic viva.

---

# 8. System Architecture

The system follows a structured data pipeline:

```text
Raw Dataset
    |
    v
Data Cleaning and Preprocessing
    |
    v
Exploratory Data Analysis
    |
    v
Feature Engineering
    |
    v
Machine Learning Model Training
    |
    v
Model Evaluation and Churn Prediction
    |
    v
SQL Analytics and Power BI Exports
    |
    v
Retention Dashboard and Business Insights
```

## 8.1 Architecture Explanation

First, the raw dataset is stored in the `data/raw` folder. The preprocessing script reads the raw CSV file, cleans it, corrects data types, handles missing values, and creates engineered features. The cleaned data is stored in `data/processed`.

EDA scripts use the cleaned data to generate charts and business insights. Machine learning models are trained on the cleaned data and compared using standard classification metrics. The best model is used to create churn probabilities and risk bands. These outputs are exported as CSV files for Power BI.

The SQL layer contains MySQL schema and analytical queries. The Power BI layer provides dashboard design, DAX measures, data model notes, and dashboard preview images.

---

# 9. Methodology

The project methodology follows these steps:

1. Data acquisition
2. Data cleaning
3. Data preprocessing
4. Feature engineering
5. Exploratory data analysis
6. Model training
7. Model comparison
8. Churn risk prediction
9. SQL analytics
10. Power BI dashboard preparation
11. Business insight generation

This methodology ensures that the project is not just a machine learning model, but a complete analytics system.

---

# 10. Data Cleaning and Preprocessing

Data cleaning is one of the most important steps in the project. Raw datasets often contain inconsistent column names, missing values, incorrect data types, duplicate records, and categorical values that must be processed before analysis and modeling.

## 10.1 Cleaning Steps Applied

- Standardized column names
- Converted missing-value tokens into proper null values
- Removed duplicate records
- Converted numeric columns such as tenure, monthly charges, and total charges
- Converted Yes/No columns into binary form where required
- Filled missing numeric values using median
- Filled missing categorical values using suitable default values
- Created new churn-related features
- Added outlier detection flags

## 10.2 Feature Engineering

New features were created to improve analysis and model performance:

- Tenure group
- New customer flag
- Long-term customer flag
- Estimated total charges
- Average charges per month
- High-value customer flag
- Monthly-to-total charge ratio
- Service adoption count
- Outlier count

Feature engineering improves the ability of the system to identify patterns that may not be visible from raw variables alone.

---

# 11. Exploratory Data Analysis

Exploratory Data Analysis was performed using Matplotlib and Seaborn. The goal of EDA was to understand churn behavior and identify important business patterns.

## 11.1 EDA Visualizations

The project generated 12 EDA chart images. The main visualizations include:

- Customer churn distribution
- Churn rate by contract type
- Churn rate by payment method
- Tenure distribution by churn
- Monthly charges by churn
- Total charges by churn
- Churn by internet service
- Churn by support and security services
- Churn by senior citizen status
- Numeric correlation heatmap
- Outlier summary

## 11.2 Key EDA Insights

- The overall churn rate is 26.54%, meaning nearly one in four customers has churned.
- Month-to-month contract customers are more likely to churn than one-year or two-year contract customers.
- Customers with shorter tenure show higher churn risk.
- Customers using electronic check payment often show higher churn behavior.
- Fiber optic customers may show higher churn risk, which may indicate price sensitivity or service quality concerns.
- Customers without online security or tech support are more vulnerable to churn.
- Higher monthly charges can be associated with higher churn risk when customers do not perceive enough value.

---

# 12. Machine Learning Model Development

Three classification models were trained and compared:

1. Logistic Regression
2. Decision Tree
3. Random Forest

## 12.1 Logistic Regression

Logistic Regression is a simple and interpretable classification algorithm. It is useful as a baseline model because it shows how customer features influence the probability of churn.

## 12.2 Decision Tree

Decision Tree is a rule-based model that splits the data based on feature values. It is easy to explain because it follows decision rules. However, it can overfit if not controlled.

## 12.3 Random Forest

Random Forest is an ensemble learning algorithm that combines multiple decision trees. It usually performs better than a single decision tree because it reduces overfitting and captures complex patterns.

---

# 13. Model Evaluation and Results

The models were evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC

## 13.1 Model Comparison

| Model | Accuracy | Precision | Recall | F1-score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Random Forest | 0.7629 | 0.5366 | 0.7834 | 0.6370 | 0.8461 |
| Logistic Regression | 0.7346 | 0.5000 | 0.7968 | 0.6144 | 0.8473 |
| Decision Tree | 0.7367 | 0.5026 | 0.7834 | 0.6123 | 0.8299 |

## 13.2 Best Model

The best model by F1-score is **Random Forest**.

Random Forest achieved:

- Accuracy: 0.7629
- Precision: 0.5366
- Recall: 0.7834
- F1-score: 0.6370
- ROC-AUC: 0.8461

## 13.3 Business Interpretation

For churn prediction, recall and F1-score are more important than accuracy alone. A model with high recall identifies more customers who are actually likely to churn. This is useful because missing a churn customer can result in revenue loss. Precision is also important because it helps avoid offering retention benefits to too many customers who may not churn.

Random Forest provides a good balance between precision and recall, making it suitable for retention targeting.

---

# 14. SQL Database and Analytics

The project includes a MySQL database schema and 30 professional SQL queries.

## 14.1 Database Tables

The schema includes:

- `customers`
- `customer_services`
- `customer_billing`
- `churn_predictions`
- `retention_actions`

## 14.2 SQL Query Categories

The 30 SQL queries are grouped into:

- Churn analysis
- Customer segmentation
- Revenue analysis
- Retention strategy

## 14.3 Example Business Questions Answered by SQL

- What is the overall churn rate?
- Which contract type has the highest churn rate?
- Which payment method is linked with churn?
- Which customer segments are high value?
- What is the monthly revenue lost due to churn?
- Which customers should be prioritized for retention?
- What is the revenue at risk from high-risk customers?

The SQL layer makes the project useful for database-backed business analytics and reporting.

---

# 15. Power BI Dashboard Design

The project includes a professional Power BI dashboard design with five pages:

1. Executive Summary
2. Customer Analysis
3. Churn Analysis
4. Revenue Analysis
5. Retention Dashboard

## 15.1 Executive Summary

This page provides high-level KPIs such as:

- Total customers
- Churn rate
- Monthly recurring revenue
- Revenue at risk
- High-risk customers
- Average churn probability

## 15.2 Customer Analysis

This page analyzes the structure of the customer base using:

- Tenure bands
- Contract distribution
- Internet service distribution
- Family segments
- Service adoption score

## 15.3 Churn Analysis

This page focuses on churn drivers such as:

- Tenure
- Payment method
- Internet service
- Monthly charges
- Tech support and online security

## 15.4 Revenue Analysis

This page measures financial impact using:

- Monthly revenue
- Lifetime revenue
- Revenue lost due to churn
- Revenue exposure by risk band
- High-value customer risk

## 15.5 Retention Dashboard

This page supports action planning using:

- Risk bands
- Churn probability
- Recommended actions
- Retention priority list
- Revenue at risk

---

# 16. Retention Strategy

The final goal of the project is not only to predict churn, but also to support retention planning.

## 16.1 Risk Bands

Customers are divided into churn risk bands:

- Low
- Medium
- High
- Critical

## 16.2 Risk Band Distribution

The Random Forest prediction output generated the following risk-band distribution:

- Low: 3,735
- Medium: 1,136
- High: 1,353
- Critical: 819

## 16.3 Recommended Retention Actions

Retention actions can be designed as follows:

- Critical-risk customers: Priority call and premium discount
- High-risk customers: Targeted loyalty offer
- Medium-risk customers: Service satisfaction check
- Low-risk customers: Standard engagement

## 16.4 Business Value

This approach helps the telecom company:

- Reduce customer loss
- Protect monthly recurring revenue
- Improve customer satisfaction
- Prioritize retention spending
- Focus on high-value at-risk customers

---

# 17. Project Outputs

The project produces the following outputs:

- Raw dataset file
- Cleaned dataset file
- Data cleaning pipeline
- EDA charts
- EDA business insights report
- Trained machine learning models
- Model comparison report
- Churn predictions
- Risk-band output
- MySQL schema
- 30 SQL analytical queries
- Power BI-ready CSV exports
- Power BI dashboard design specification
- Power BI dashboard preview images

---

# 18. Advantages and Limitations

## 18.1 Advantages

- End-to-end project covering data cleaning, EDA, ML, SQL, and BI.
- Uses real telecom churn dataset.
- Provides both technical and business outputs.
- Compares multiple machine learning models.
- Generates dashboard-ready files for Power BI.
- Supports practical retention decision-making.

## 18.2 Limitations

- The dataset is historical and may not represent all telecom markets.
- Real-time customer behavior is not included.
- The model is trained on structured tabular data only.
- Customer complaints, call records, network quality, and competitor pricing are not included.
- Power BI dashboard is prepared using exported CSV files rather than a live enterprise database connection.

---

# 19. Future Scope

The project can be extended in the following ways:

- Add real-time churn prediction using APIs.
- Include customer complaint and call-center data.
- Add network quality and service outage data.
- Use advanced models such as XGBoost or LightGBM.
- Add model explainability using SHAP.
- Build a web application for churn scoring.
- Connect Power BI directly to MySQL for automatic refresh.
- Add automated retention campaign tracking.
- Include customer lifetime value prediction.

---

# 20. Conclusion

The **Telecom Customer Churn Prediction & Retention Analytics System** successfully demonstrates an end-to-end data analytics and machine learning solution for a real business problem. The project cleans and processes the Telco Customer Churn dataset, performs exploratory analysis, trains and compares multiple machine learning models, generates churn predictions, and supports business decision-making through SQL analytics and Power BI dashboard design.

The Random Forest model performed best based on F1-score, making it suitable for identifying customers likely to churn. The project also provides churn risk bands and retention recommendations, which can help telecom companies focus their efforts on high-risk and high-value customers.

Overall, the project is useful for academic evaluation, interview presentation, and resume demonstration because it combines technical implementation with business insight.

---

# 21. References

- Telco Customer Churn Dataset
- Python Documentation
- Pandas Documentation
- NumPy Documentation
- Scikit-learn Documentation
- Matplotlib Documentation
- Seaborn Documentation
- MySQL Documentation
- Microsoft Power BI Documentation

---

# Interview Presentation Summary

This project can be explained in an interview as:

> I developed an end-to-end Telecom Customer Churn Prediction and Retention Analytics System. The project uses the Telco Customer Churn dataset with 7,043 records. I cleaned the data using Pandas and NumPy, performed EDA using Matplotlib and Seaborn, trained Logistic Regression, Decision Tree, and Random Forest models, and compared them using accuracy, precision, recall, F1-score, and ROC-AUC. Random Forest performed best by F1-score. I also created a MySQL schema with 30 SQL queries and prepared Power BI dashboard outputs for executive summary, customer analysis, churn analysis, revenue analysis, and retention planning.

---

# Resume Description

**Telecom Customer Churn Prediction & Retention Analytics System**

- Built an end-to-end machine learning and business analytics system to predict telecom customer churn and support retention strategy.
- Cleaned and processed 7,043 customer records using Pandas and NumPy, handling missing values, duplicates, data types, outliers, and feature engineering.
- Performed EDA using Matplotlib and Seaborn to identify churn patterns across tenure, contracts, payment methods, services, and billing behavior.
- Trained and compared Logistic Regression, Decision Tree, and Random Forest models using accuracy, precision, recall, F1-score, and ROC-AUC.
- Achieved best model performance with Random Forest, reaching approximately 0.637 F1-score and 0.846 ROC-AUC.
- Designed a MySQL schema and 30 SQL queries for churn analysis, segmentation, revenue analysis, and retention strategy.
- Created Power BI dashboard design and dashboard-ready CSV exports for executive and operational decision-making.

**Technologies:** Python, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, MySQL, Power BI
