# Customer Churn — Task 04

## Project
Document model limitations and retention recommendations for a fictional customer-churn practice case.

## Folder contents
- `data/`: original supplied practice input, dictionary, and validation template.
- `src/run_analysis.py`: reproducible baseline model and validation checks.
- `reports/model-card.md`: model purpose, confusion matrix, limitations, and reproducibility notes.
- `reports/retention-memo.md`: targeted retention experiment proposals and safeguards.
- `evidence/`: test predictions, evaluation metrics, contract-level descriptive summary, and validation results.

## Requirements
Python 3.10+ recommended. Install dependencies:
```bash
pip install -r requirements.txt
```

## Run
From this project folder:
```bash
python src/run_analysis.py
```
The script reads `data/practice-data-original.csv`, validates the input, creates a stratified 75/25 split (random_state=42), fits a logistic-regression pipeline, and refreshes the evidence CSV/JSON files. The report metrics are based on the supplied dataset and fixed random seed.

## Assumptions and limitations
- The supplied data is fictional practice data, not a real client dataset.
- `churn` is treated as binary 0/1.
- `monthly_charge` units/currency are unspecified; no currency is assumed.
- The identifier is excluded from training. It has repeated values in the supplied data, so its semantics need clarification.
- Missing values are not silently imputed; the validation check rejects them.
- The model is an educational baseline, not production-ready. See the model card for the confusion matrix and limitations.

## Workflow
Original supplied CSV -> input checks -> stratified train/test split -> preprocessing + logistic regression -> test predictions and confusion matrix -> model card and retention memo.

## Privacy and safety
No credentials, real customer records, external accounts, or production systems are used.
