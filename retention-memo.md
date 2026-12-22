# Retention Memo — Simulated Customer Churn (Task 04)

## Context
This memo uses only the supplied fictional practice dataset. It proposes experiments, not proven interventions. The dataset contains 160 rows and an overall churn-label rate of 20.0%.

## Descriptive observations
- Annual: 54 records; 10 churn labels; 18.5% observed churn.
- Monthly: 51 records; 10 churn labels; 19.6% observed churn.
- Quarterly: 55 records; 12 churn labels; 21.8% observed churn.

The small differences between contract groups should not be over-interpreted. The model's churn recall is 0.250 on the held-out test split, so it misses some churn cases. Use model scores only as one prioritization signal, not as a definitive label.

## Targeted retention experiments
1. **Early-tenure onboarding test:** Among eligible new customers, randomly assign an enhanced onboarding/check-in experience versus the current standard. Compare churn over a pre-defined follow-up period.
2. **Support follow-up test:** For customers reporting support tickets, test a timely service-recovery follow-up versus the standard process. Track resolution time, repeat tickets, and churn.
3. **Contract information test:** Offer a clear, non-pressuring explanation of available contract options to customers who request it; compare engagement and churn against the standard information flow. Do not assume a contract change will reduce churn.

## Measurement and safeguards
- Define eligibility, randomization, follow-up window, and primary outcome before launch.
- Track churn rate and supporting measures (ticket recurrence, resolution time, opt-out/complaint rate).
- Report sample sizes and uncertainty; avoid claiming success from small differences.
- Keep an appropriate holdout group and stop an experiment if complaints or customer harm increase.
- Do not use sensitive personal information or make automatic adverse decisions.
- These are proposed experiments only; no intervention was run and no causal effect is claimed.

## Recommendation
First improve data quality and validate the model on a larger, representative, time-separated dataset. In parallel, pilot one low-risk onboarding or support experiment with a clear control group. Treat all results as exploratory until independently validated.
