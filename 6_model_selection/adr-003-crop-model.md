# ADR-003: Support Vector Machine for Crop Recommendation

- **Status:** Proposed for further validation; not approved for farm-level deployment.
- **Date:** 2026-12-28
- **Decision owner:** Data Science project team

## Context

The crop recommendation task predicts one of eight crop classes from agricultural field conditions. The notebook describes data preparation that includes loading the farm survey, cleaning crop labels, encoding categorical soil information, scaling features, and splitting the data.

An important data-cleaning result is that 14 raw crop labels were reduced to eight classes after correcting whitespace and label inconsistencies. This matters because a model should learn crop categories, not accidental spelling or formatting differences.

A feed-forward neural network was trained for 50 epochs with batch size 32 and a 20% validation split. Its reported test accuracy is **0.4757**.

Five classical classifiers were compared using 5-fold stratified cross-validation on the training data:

| Classifier | Mean CV accuracy | Standard deviation |
|---|---:|---:|
| Support Vector Machine | 0.4519 | 0.0125 |
| Random Forest | 0.4519 | 0.0076 |
| Logistic Regression | 0.4477 | 0.0194 |
| AdaBoost | 0.4287 | 0.0098 |
| K-Nearest Neighbors | 0.3909 | 0.0099 |

The notebook's selection function chooses the first classifier in the sorted results table. Because SVM and Random Forest have the same rounded mean CV accuracy, SVM is selected. The selected SVM then achieves **0.4695 test accuracy** on 1,131 observations.

## Decision criteria

1. Compare classical models using the same 5-fold stratified cross-validation procedure.
2. Consider both mean accuracy and fold-to-fold stability.
3. Evaluate the selected model on the held-out test set.
4. Inspect per-crop performance because a model can have acceptable overall accuracy while failing on particular crops.
5. Prefer a model that is reproducible and operationally understandable.
6. Do not recommend farm-level use unless the error profile is acceptable for the consequences of a wrong crop recommendation.

## Options considered

### Option A — Support Vector Machine

- Mean 5-fold CV accuracy: 0.4519.
- Standard deviation: 0.0125.
- Held-out test accuracy: 0.4695.
- Selected by the notebook because it appears first among the highest mean CV results.
- Weakness: it is tied with Random Forest on rounded mean CV accuracy and has a higher standard deviation.

### Option B — Random Forest

- Mean 5-fold CV accuracy: 0.4519.
- Standard deviation: 0.0076.
- It ties SVM on the reported mean and has lower fold-to-fold variation.
- Weakness: the notebook's selection rule does not select it because SVM appears first in the sorted table. A tie-break rule based on stability was not specified in advance.

### Option C — Logistic Regression

- Mean 5-fold CV accuracy: 0.4477.
- Standard deviation: 0.0194.
- Slightly lower mean CV accuracy and higher variation than SVM and Random Forest.

### Option D — AdaBoost

- Mean 5-fold CV accuracy: 0.4287.
- Standard deviation: 0.0098.
- Lower mean accuracy than the leading candidates.

### Option E — K-Nearest Neighbors

- Mean 5-fold CV accuracy: 0.3909.
- Standard deviation: 0.0099.
- Lowest mean accuracy among the five classical models evaluated.

### Option F — Neural Network

- Reported held-out test accuracy: 0.4757.
- This is slightly higher than the selected SVM's reported test accuracy of 0.4695.
- However, the notebook's comparison plot places the neural network's **test accuracy** beside the classical models' **cross-validation means**. These are not equivalent evaluation results, so the plot does not establish a fair winner between the neural network and classical classifiers.

## Decision

Use the SVM as the **provisional classical-model selection** because it has the highest reported mean CV accuracy (tied with Random Forest) and is the model selected by the notebook's stated rule.

This is not a claim that SVM is definitively better than Random Forest or the neural network:

- Random Forest has the same rounded mean CV accuracy and a lower standard deviation.
- The neural network's test accuracy (0.4757) is higher than the SVM's test accuracy (0.4695).
- The neural network and classical models were not compared using the same evaluation protocol.

The current results are not strong enough to justify an automated crop recommendation system for farmers. The SVM's class report shows severe weaknesses, including **0.00 recall for maize** and **0.08 recall for rice**. A model that misses these classes so frequently can provide misleading recommendations even if its overall accuracy appears acceptable.

## Consequences

### Positive consequences

- The model choice follows a documented 5-fold stratified cross-validation process.
- The selected model has a reproducible held-out test result.
- The comparison exposes that the available environmental features do not separate all eight crop classes reliably.

### Negative consequences and risks

- Overall test accuracy is only 0.4695.
- Maize recall is 0.00 and rice recall is 0.08 in the reported SVM classification report.
- SVM and Random Forest tie on rounded mean CV accuracy; the original selection rule does not resolve the tie using stability.
- Neural-network test accuracy is higher than SVM test accuracy, but the evaluation protocols differ.
- The current feature set may not contain enough information to distinguish crops under overlapping environmental conditions.

### Operational requirements

- Do not use the current model to make unattended planting decisions.
- Treat outputs as exploratory suggestions requiring agronomist review.
- Evaluate all candidate models on the same folds or a consistent repeated cross-validation protocol.
- Define a tie-break rule before comparing results; for example, use lower standard deviation only after mean performance is tied within a pre-defined tolerance.
- Compare the neural network and classical candidates using equivalent validation procedures.
- Investigate class-level errors, especially maize and rice.
- Explore additional informative features and improve label quality before increasing model complexity.

### Evidence that would reverse this decision

Reconsider the SVM if a fair, repeated comparison shows that Random Forest or the neural network performs better and more consistently. Do not approve deployment until class-level performance meets agronomically defined acceptance thresholds and the model is validated on data representative of the intended farming context.

## Figures

Export the classical-model cross-validation chart:

`figures/adr-003-classifier-cross-validation.png`

![Classifier cross-validation comparison](figures/adr-003-classifier-cross-validation.png)

The per-class recall chart makes the selected SVM's weak crop classes visible:

`figures/adr-003-classification-report.png`

![Selected SVM recall by crop class](figures/adr-003-classification-report.png)

The neural-network training curves are intentionally not reconstructed from summary metrics. Export them directly from the notebook run if you want to include them.
