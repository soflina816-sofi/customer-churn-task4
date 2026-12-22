from pathlib import Path
import json
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "practice-data-original.csv"
EVIDENCE = ROOT / "evidence"
EVIDENCE.mkdir(exist_ok=True)

def validate_input(frame):
    required = ["customer_id", "tenure_months", "monthly_charge", "tickets", "contract", "churn"]
    missing = [c for c in required if c not in frame.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))
    if frame.empty:
        raise ValueError("Input is empty")
    if frame[required].isna().any().any():
        raise ValueError("Missing values detected; no automatic imputation is performed")
    if not frame["tenure_months"].between(0, 60).all():
        raise ValueError("tenure_months must be between 0 and 60 for this practice case")
    if not frame["monthly_charge"].ge(0).all() or not frame["tickets"].ge(0).all():
        raise ValueError("monthly_charge and tickets must be non-negative")
    if not frame["contract"].isin(["Monthly", "Quarterly", "Annual"]).all():
        raise ValueError("contract contains an undocumented category")
    if not frame["churn"].isin([0, 1]).all():
        raise ValueError("churn must be encoded as 0 or 1")
    return "Accepted: input passed documented checks"

df = pd.read_csv(DATA)
print(validate_input(df))
features = ["tenure_months", "monthly_charge", "tickets", "contract"]
X_train, X_test, y_train, y_test = train_test_split(
    df[features], df["churn"], test_size=0.25, random_state=42, stratify=df["churn"]
)
prep = ColumnTransformer([
    ("numeric", StandardScaler(), ["tenure_months", "monthly_charge", "tickets"]),
    ("contract", OneHotEncoder(handle_unknown="ignore"), ["contract"])
])
model = Pipeline([
    ("preprocess", prep),
    ("classifier", LogisticRegression(class_weight="balanced", max_iter=1000, random_state=42))
])
model.fit(X_train, y_train)
pred = model.predict(X_test)
tn, fp, fn, tp = confusion_matrix(y_test, pred, labels=[0, 1]).ravel()
metrics = {
    "test_rows": int(len(y_test)),
    "accuracy": float(accuracy_score(y_test, pred)),
    "precision_churn": float(precision_score(y_test, pred, zero_division=0)),
    "recall_churn": float(recall_score(y_test, pred, zero_division=0)),
    "f1_churn": float(f1_score(y_test, pred, zero_division=0)),
    "tn": int(tn), "fp": int(fp), "fn": int(fn), "tp": int(tp)
}
pd.DataFrame({
    "customer_id": df.loc[y_test.index, "customer_id"].values,
    "actual_churn": y_test.values,
    "predicted_churn": pred
}).to_csv(EVIDENCE / "test_predictions.csv", index=False)
(EVIDENCE / "evaluation-metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
print(json.dumps(metrics, indent=2))

checks = []
for test_id, label, frame, expected in [
    ("T01", "Normal input", df, "Input is accepted"),
    ("T02", "Missing or empty input", df.iloc[0:0], "Input is empty"),
]:
    try:
        obs = validate_input(frame)
        passed = expected == "Input is accepted"
    except Exception as exc:
        obs = str(exc)
        passed = expected in obs
    checks.append([test_id, label, expected, obs, "PASS" if passed else "FAIL", "Evidence: validation-results.csv"])
bad = df.head(1).copy()
bad.loc[bad.index[0], "tenure_months"] = 75
try:
    obs = validate_input(bad); passed = False
except Exception as exc:
    obs = str(exc); passed = "between 0 and 60" in obs
checks.append(["T03", "Constraint violation", "Tenure above 60 is rejected", obs, "PASS" if passed else "FAIL", "Evidence: validation-results.csv"])
pd.DataFrame(checks, columns=["test_id","test_case","expected","observed","pass_fail","evidence"]).to_csv(EVIDENCE / "validation-results.csv", index=False)
