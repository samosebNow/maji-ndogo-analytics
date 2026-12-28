# ADR-002: Support Vector Classifier for Chemical-Signature Classification

- **Status:** Proposed; reported evaluation must be corrected before this decision is treated as validated.
- **Date:** 2026-12-28
- **Decision owner:** Data Science project team

## Context

The notebook classifies brew-quality observations using chemical measurements. The target is converted into two classes: quality scores of 5 or higher are labelled `1`, while scores of 4 or lower are labelled `0`. The dataset includes chemical measurements such as acidity, residual sugar, chlorides, density, pH, sulphates and alcohol.

The data is split into 75% training and 25% testing using `random_state=42`. A `StandardScaler` is fitted on the training features and then applied to the test features, which avoids fitting the scaler on test data.

A Support Vector Classifier (SVC) is used as the baseline. The notebook then searches over:

- `C`: `[0.1, 1, 10]`
- `gamma`: `[0.01, 0.1, 1]`

The notebook reports the following expected outputs:

| Metric | Baseline | Tuned SVC |
|---|---:|---:|
| Accuracy | 0.9705 | 0.9723 |
| Reported log-loss | 1.020245 | 0.9564801 |

The reported best parameters are `C=10` and `gamma=0.01`.

## Decision criteria

1. Generalisation to unseen observations.
2. Log-loss should be used correctly because it evaluates the quality of probability estimates and penalises confident wrong predictions.
3. Accuracy should be reported alongside log-loss, not used as the only measure.
4. Preprocessing must be fitted on training data only.
5. The tuned model should improve on the baseline using a valid, reproducible evaluation procedure.
6. The selected parameters must be easy to reproduce.

## Options considered

### Option A — Baseline SVC

- Uses `gamma='auto'` and `random_state=40`.
- Provides a reference point before tuning.
- Reported accuracy: 97.05%.
- Reported log-loss: 1.020245, but the notebook calculates this using hard class predictions rather than predicted probabilities.

### Option B — Tuned SVC

- Uses `probability=True` and a grid over `C` and `gamma`.
- Reported best parameters: `C=10`, `gamma=0.01`.
- Reported accuracy: 97.23%.
- Reported log-loss: 0.9564801, but the notebook's test evaluation also passes hard class predictions to the custom log-loss function.

### Option C — Another classifier family

A different classifier could be evaluated if a corrected SVC evaluation does not meet the required performance criteria. The notebook does not provide a comparable alternative model result, so there is not enough evidence to select one here.

## Decision

Keep the tuned SVC as the **candidate configuration for further validation**, using `C=10` and `gamma=0.01`.

Do **not** claim that the reported reduction in test log-loss proves an improvement yet. There is a methodological problem in the notebook:

- The custom log-loss function is designed around probability values.
- The baseline test cell calls `svc.predict(X_test)`, which returns hard class labels.
- The tuned test cell also calls `svc_tuned.predict(X_test)`, rather than `predict_proba(X_test)`.
- The grid-search scorer requests `predict_proba`, but the custom function is written as a binary probability calculation and must be checked against the two-column probability output returned by a binary SVC.

Therefore, the reported accuracy values may be retained as the notebook's stated outputs, but the reported log-loss values must be treated as **unverified** until the scoring function and evaluation call are corrected and rerun.

## Consequences

### Positive consequences

- The notebook establishes a baseline-versus-tuned workflow.
- The search space is explicit and reproducible.
- The scaler is fitted on training data only.
- The reported accuracy improvement is small but measurable in the notebook's expected output.

### Negative consequences and risks

- The current test log-loss calculation is not a valid probability-based log-loss evaluation.
- The custom scoring function may not correctly handle the two-column probability matrix returned by `predict_proba`.
- The apparent log-loss improvement must not be presented as confirmed evidence until fixed.
- The accuracy improvement from 97.05% to 97.23% is modest and should be interpreted with the test-set size and uncertainty in mind.

### Required correction before approval

1. For binary classification, obtain the probability of the positive class, for example `svc.predict_proba(X_test)[:, 1]`.
2. Use a validated binary log-loss implementation or ensure the custom function receives the correct one-dimensional positive-class probability vector.
3. For GridSearchCV, verify that the scorer is compatible with the estimator's `predict_proba` output and the target encoding.
4. Re-run baseline and tuned evaluation on the same held-out test set.
5. Report accuracy, log-loss, and preferably a confusion matrix and class-level precision/recall.
6. Save the corrected outputs and update this ADR.

## Evidence that would reverse this decision

Reject or replace the tuned SVC if corrected evaluation shows no meaningful improvement over the baseline, if probability estimates are poorly calibrated, or if another model provides better performance and operational simplicity under the same validation protocol.

## Figure

Only add this figure after correcting and rerunning the log-loss evaluation:

`figures/adr-002-svc-baseline-vs-tuned.png`

![Baseline and tuned SVC comparison](figures/adr-002-svc-baseline-vs-tuned.png)

