# Model Selection

## 1. Logistic Regression

Logistic Regression is used as a baseline model.
It is simple, fast, and easy to interpret.
We set max_iter=1000 to allow the model enough iterations to converge.

## 2. Random Forest

Random Forest combines multiple decision trees to improve prediction performance.
We use 200 trees and limit the maximum depth to 8 to control model complexity.
The random_state is set to 42 for reproducibility.

## 3. Gradient Boosting

Gradient Boosting builds models sequentially, where each model tries to correct errors made by previous models.
We use 100 estimators, a learning rate of 0.1, and a maximum depth of 3.
These settings provide a balance between learning capacity and model complexity.

## Evaluation

All three models are evaluated using the same training and testing split.
We compare their AUC, F1-score, prediction latency, and model size.
The final model should provide a good balance between predictive performance and deployment requirements.
## Promotion Gate

The p95 latency budget is 25 ms. All three evaluated candidates are below this limit, while the budget keeps prediction latency bounded for deployment.

The minimum F1 gain is 0.005. A candidate must improve F1 by at least 0.005 over the current champion before replacing it, avoiding promotion for negligible changes.
