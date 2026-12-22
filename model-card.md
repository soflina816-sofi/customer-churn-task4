# Model Card — Simulated Customer Churn (Task 04)

## Purpose and scope
A baseline binary classifier for the supplied fictional customer-churn practice dataset. It is for learning and demonstration only, not for real customer decisions or production use.

## Data
- Source: supplied `practice-data.csv` (copied unchanged to `data/practice-data-original.csv`).
- Shape: 160 rows and 6 columns.
- Target: `churn` (0 = not churned, 1 = churned, as represented in the supplied data).
- Features: `tenure_months`, `monthly_charge`, `tickets`, and `contract`.
- `customer_id` is retained for traceability in prediction evidence but excluded from model training.
- No missing values were observed in the supplied file.
- The supplied dictionary describes all six fields as fictional practice values. Units are retained as supplied; no currency is assumed for `monthly_charge`.

## Method and reproducibility
- Model: scikit-learn logistic regression in a pipeline.
- Numeric fields are standardized; `contract` is one-hot encoded.
- `class_weight="balanced"` is used because the target is imbalanced.
- Split: stratified 75% training / 25% test, `random_state=42`.
- No hyperparameter search or external data was used.

## Test-set results
Test rows: 40

| Metric | Result |
|---|---:|
| Accuracy | 0.525 |
| Churn precision | 0.133 |
| Churn recall | 0.250 |
| Churn F1 | 0.174 |

Confusion matrix (actual rows; predicted columns; class order 0, 1):

| | Predicted 0 | Predicted 1 |
|---|---:|---:|
| Actual 0 | 19 | 13 |
| Actual 1 | 6 | 2 |

Interpretation: the test split contains 8 churn cases. The model identified 2 of them and missed 6; it also flagged 13 non-churn cases as churn. Churn precision and recall are weak on this small test split, so predictions should not be treated as reliable individual decisions.

## Limitations
1. Only 160 fictional rows and four predictors are available; results may not generalize.
2. The target is imbalanced (20% churn in the supplied data), and the test split has only 8 churn cases. Metrics can vary substantially with another split.
3. The supplied `customer_id` field has 8 unique values across 160 rows (repeated identifiers). It is excluded from training; the data owner should clarify this structure before any real use.
4. No time-based split, external validation, calibration assessment, fairness analysis, or causal analysis was performed.
5. Contract-level differences are descriptive only and do not prove that contract type causes churn.
6. `monthly_charge` units/currency and the operational meaning of `tickets` are not further specified in the dictionary.
7. The model may produce false positives and false negatives; do not automatically contact, penalize, or deny service to customers based only on its output.

## Intended use and monitoring
Use only as a reproducible educational baseline. Before any real-world use, obtain authorized representative data, confirm field definitions and label quality, validate on a later time period, assess subgroup performance and calibration, review privacy and fairness, and monitor drift and error rates.
