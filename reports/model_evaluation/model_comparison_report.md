# Churn Prediction Model Comparison

## Models Compared

- Logistic Regression
- Decision Tree
- Random Forest

## Metric Summary

| model | accuracy | precision | recall | f1_score | roc_auc |
| --- | --- | --- | --- | --- | --- |
| Random Forest | 0.7630 | 0.5366 | 0.7834 | 0.6370 | 0.8461 |
| Logistic Regression | 0.7346 | 0.5000 | 0.7968 | 0.6144 | 0.8473 |
| Decision Tree | 0.7367 | 0.5026 | 0.7834 | 0.6123 | 0.8299 |

## Best Model

The best model by F1-score is **Random Forest** with F1-score **0.6370**, recall **0.7834**, precision **0.5366**, and ROC-AUC **0.8461**.

## Business Interpretation

- Accuracy shows overall correctness, but churn projects should not rely on accuracy alone because churned customers are often the minority class.
- Recall is important because it measures how many actual churn customers are found. Higher recall means fewer at-risk customers are missed.
- Precision matters because it shows how many predicted churn customers are truly at risk. Higher precision reduces unnecessary retention offers.
- F1-score balances precision and recall, making it a practical model-selection metric for retention campaigns.
- ROC-AUC measures how well the model separates churners from non-churners across thresholds.

## Model-Specific Explanation

- Logistic Regression is usually the most interpretable baseline. It is useful when the business needs a simple, explainable churn-risk model.
- Decision Tree is easy to explain through rules, but it can overfit if not restricted. It helps identify clear customer segments.
- Random Forest usually performs better on mixed telecom behavior patterns because it combines many trees and reduces overfitting.

## Classification Reports

### Logistic Regression

Classification report:

```text
              precision    recall  f1-score   support

           0       0.91      0.71      0.80      1035
           1       0.50      0.80      0.61       374

    accuracy                           0.73      1409
   macro avg       0.70      0.75      0.71      1409
weighted avg       0.80      0.73      0.75      1409

```

Confusion matrix:

```text
[[737 298]
 [ 76 298]]
```

### Decision Tree

Classification report:

```text
              precision    recall  f1-score   support

           0       0.90      0.72      0.80      1035
           1       0.50      0.78      0.61       374

    accuracy                           0.74      1409
   macro avg       0.70      0.75      0.71      1409
weighted avg       0.80      0.74      0.75      1409

```

Confusion matrix:

```text
[[745 290]
 [ 81 293]]
```

### Random Forest

Classification report:

```text
              precision    recall  f1-score   support

           0       0.91      0.76      0.82      1035
           1       0.54      0.78      0.64       374

    accuracy                           0.76      1409
   macro avg       0.72      0.77      0.73      1409
weighted avg       0.81      0.76      0.77      1409

```

Confusion matrix:

```text
[[782 253]
 [ 81 293]]
```
