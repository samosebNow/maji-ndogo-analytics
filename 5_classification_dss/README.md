# Maji Ndogo Classification Decision Support System

![portfolio-checks](https://github.com/<YOUR-GITHUB-USERNAME>/<YOUR-REPOSITORY>/actions/workflows/portfolio-checks.yml/badge.svg)

> **Status: portfolio prototype — not approved for operational planting or pollution decisions.**
>
> This manual documents the classification work completed in the Maji Ndogo learning project. Two validation issues remain unresolved: the pollution-audit threshold results in the notebook do not support the claimed improvement at `0.3`, and the crop-balancing workflow upsamples before splitting the data, which can place duplicated records in both training and test sets. Resolve these issues and rerun the evaluation before treating the results as deployment evidence.

## 1. Purpose and scope

This module documents a prototype Decision Support System (DSS) built from the Maji Ndogo farm survey. It explores two related classification tasks: recommending a crop class from environmental and geographic field measurements, and identifying fields whose pollution score exceeds the project's `0.7` threshold. The intended reader is a district agricultural officer or Ministry analyst who needs to understand what the model can suggest, what evidence supports those suggestions, and when a person must take over.

The system is **decision support, not an autonomous decision-maker**. Do not use it as the sole basis for planting, land allocation, pollution enforcement, compensation, farmer eligibility, or any other action with material consequences. Do not treat a predicted crop as proof that a crop will thrive, or a pollution flag as a laboratory finding. The models were developed on a project survey and have not been shown to generalize to new districts, seasons, instruments, or populations. Confirm field conditions independently and obtain appropriate agronomic or environmental assessment before acting.

## 2. How the system decides

### Crop recommendation

The crop classifier receives ten recorded field characteristics:

- Elevation
- Rainfall
- Minimum, maximum, and average temperature
- Soil fertility
- Soil pH
- Pollution level
- Slope
- Plot size

It returns one of eight crop labels: banana, cassava, coffee, maize, potato, rice, tea, or wheat.

The project compares Logistic Regression with a Random Forest. In everyday terms, Logistic Regression draws relatively simple boundaries between crop groups. A Random Forest asks many decision trees to make a prediction and combines their votes. The notebook's balanced-data comparison reports better overall results for the Random Forest than Logistic Regression: accuracy `0.8352` and macro F1 `0.8206`, compared with `0.4255` and `0.4143` respectively.

The model's crop-level F1 score is a summary of how well it identified that crop across an evaluation set. **It is not the probability that one particular field's prediction is correct.** The current notebook does not establish calibrated, per-field prediction probabilities. Operators must not read a crop's F1 score as a confidence percentage for an individual field.

### Pollution audit

The audit defines a heavily polluted field as one with `Pollution_level > 0.7`. A Logistic Regression model uses nine environmental features (excluding the pollution score itself) to estimate whether a field belongs to that category.

A threshold converts the estimated probability into a flag. A lower threshold generally flags more fields, which can catch more polluted fields but also creates more false alarms. Missing a polluted field (false negative) may leave a harmful condition uninvestigated; incorrectly flagging a clean field (false positive) consumes inspection time and can cause avoidable concern.

**Current release decision: do not adopt `0.3` as an operating threshold yet.** Re-running the supplied notebook's stated pipeline against the supplied survey database produced the following result on the fixed test split:

| Threshold | Accuracy | Precision (polluted) | Recall (polluted) | F1 (polluted) |
|---:|---:|---:|---:|---:|
| 0.5 | 0.9381 | 0.0000 | 0.0000 | 0.0000 |
| 0.3 | 0.9381 | 0.0000 | 0.0000 | 0.0000 |

At both thresholds, the model predicted every test field as clean (1,061 clean and 70 heavily polluted observations in the test set). This directly conflicts with the notebook's narrative summary, which reports approximately `0.85/0.55` precision/recall at `0.5` and `0.60/0.80` at `0.3`. The detailed expected-output block also shows zero recall at both thresholds. These results must be reconciled in the notebook before the audit can be given an operational protocol.

**Until corrected:** treat the pollution classifier as an unvalidated research output. Do not use its flags or non-flags to prioritize, clear, or close field inspections. Follow the Ministry's existing inspection procedure.

## 3. Crop trust tiers

The table below translates the notebook's reported crop-level F1 scores into **provisional review bands for this portfolio exercise only**. The cutoffs are governance choices, not scientifically validated safety thresholds. They must not be interpreted as per-field prediction probabilities.

| Crop | Reported F1 | Provisional tier | Required operator action |
|---|---:|---|---|
| Rice | 0.93 | Follow with routine verification | Treat as a model suggestion only; confirm rainfall, water access, soil and local agronomic suitability before recommending. |
| Tea | 0.92 | Follow with routine verification | Confirm soil acidity and local suitability; record the independent check. |
| Coffee | 0.89 | Spot-check | Verify the field conditions and consult an extension officer before issuing a recommendation. |
| Maize | 0.89 | Spot-check | Verify the field conditions and consult an extension officer before issuing a recommendation. |
| Banana | 0.86 | Spot-check | Verify the field conditions and consult an extension officer before issuing a recommendation. |
| Cassava | 0.85 | Spot-check | Verify the field conditions and consult an extension officer before issuing a recommendation. |
| Potato | 0.82 | Spot-check | Verify the field conditions and consult an extension officer before issuing a recommendation. |
| Wheat | 0.41 | Human review required | Do not rely on the model's wheat recommendation. Obtain an independent agronomic assessment. |

**Provisional band definitions**

- **Routine verification (F1 ≥ 0.90):** the class performed strongly in the reported evaluation, but field-level checks remain mandatory.
- **Spot-check (0.80 ≤ F1 < 0.90):** verify the recommendation against observed field conditions and seek an extension officer's review.
- **Human review required (F1 < 0.80):** do not issue a recommendation from the model alone.

The notebook reports wheat as the weakest class (`F1 = 0.41`) despite wheat being the most frequent crop in the original survey (1,342 of 5,654 records). The class frequency does not guarantee that the environmental measurements distinguish wheat cleanly from other crops. The notebook describes overlapping environmental conditions as a likely explanation, but the exact crop pairs must be confirmed from the executed confusion matrix before naming them in field guidance.

**Evidence:** `figures/fig-01-crop-f1-by-class.png` and `figures/fig-02-crop-confusion-matrix.png`.

![Crop F1 score by class](figures/fig-01-crop-f1-by-class.png)

![Crop classification confusion matrix](figures/fig-02-crop-confusion-matrix.png)

## 4. Pollution audit protocol

### Current protocol: model output is not actionable

The notebook's threshold experiment does not currently demonstrate that `0.3` catches more heavily polluted fields. Therefore:

1. Do not use the model's clean/flagged output to decide whether a field is safe.
2. Continue to use the established field inspection and environmental testing process.
3. If the model is rerun after correction, record the model version, threshold, test-set results, and number of fields flagged.
4. Have the pollution-response lead review the confusion matrix and the number of false alarms and missed polluted fields before authorizing any threshold.
5. Only the designated Ministry model owner and pollution-response lead may approve a threshold change. Field officers must not change it locally.

A future operating threshold must be selected from validated evidence, not chosen solely because it is lower. The approval record must state how many polluted fields are caught, how many are missed, how many clean fields are incorrectly flagged, and the inspection capacity available to investigate those flags.

**Evidence:** `figures/fig-03-pollution-threshold-comparison.png` (capture this after the notebook's threshold results have been corrected and rerun).

![Pollution audit threshold comparison](figures/fig-03-pollution-threshold-comparison.png)

## 5. Known failure modes and override rules

1. **Wheat is poorly identified.** Its reported F1 (`0.41`) is substantially below every other crop. Any wheat prediction requires independent human review.
2. **Crop classes can be confused.** The confusion matrix should be checked for the largest off-diagonal cells. Until those exact pairs are documented from the executed output, operators must not assume the model reliably separates crops with similar environmental requirements.
3. **The pollution classifier currently misses every positive test case at both tested thresholds.** A `Clean` prediction must never be treated as evidence that a field is unpolluted.
4. **The crop evaluation may be optimistic.** The notebook upsamples minority classes before the train/test split. Because upsampling samples with replacement, duplicated copies of the same original row may appear in both sets. This can make the test set less independent and inflate performance. Rebuild the evaluation by splitting first and upsampling only the training set, then rerun all crop metrics.
5. **The data is a project survey, not a guarantee of future conditions.** New locations, seasons, measurement practices, and environmental changes may reduce performance.

### Operator override rules

- Override a crop recommendation when field observations, local agronomic knowledge, or a qualified extension officer contradict it.
- Route every wheat recommendation to human review.
- Do not use a pollution-model non-flag to clear a field.
- Escalate unusual, incomplete, out-of-range, or contradictory input data rather than forcing a prediction.
- Record the field identifier, model output, reason for override, reviewer, and final decision so future model reviews can learn from disagreements.

## 6. Verification

The automated tests in `tests/test_module_integrity.py` check that the module does not contain prohibited data, notebook, or model files; every image referenced by this README exists; every image in `figures/` is referenced; and the six required sections remain present. GitHub Actions runs these checks on every push and pull request.

A green badge means the repository passed those mechanical publishing checks in that run. It does **not** prove that the model is accurate, that the threshold is safe, that the figures support the claims, or that the manual is agronomically approved. The model-validation issues described above remain release blockers until corrected and independently reviewed.

