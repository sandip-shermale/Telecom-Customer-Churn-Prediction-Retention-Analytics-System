# Model Evaluation Summary

The project compares three churn prediction models:

- Logistic Regression
- Decision Tree
- Random Forest

## Evaluation Metrics

- Accuracy: Overall percentage of correct predictions.
- Precision: Of the customers predicted to churn, how many actually churned.
- Recall: Of the actual churn customers, how many the model successfully found.
- F1-score: Balanced score between precision and recall.
- ROC-AUC: Ability of the model to separate churn and non-churn customers across thresholds.

## Business Interpretation

For telecom churn prediction, recall and F1-score are usually more important than accuracy alone. Missing a likely churn customer can mean lost revenue, while a false positive usually means the company may offer a retention benefit to a customer who was not going to leave.

## Expected Model Behavior

- Logistic Regression is a strong baseline and easier to explain to business users.
- Decision Tree provides readable decision rules but may overfit if not controlled.
- Random Forest usually gives stronger predictive performance because it combines many decision trees.

## Final Selection Rule

Select the model with the best F1-score, then review recall and precision to decide whether the business prefers finding more churners or reducing unnecessary retention offers.
