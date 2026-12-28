# Model Selection Decision Records

This folder documents three model-selection decisions from the Maji Ndogo agricultural data-science case study. The purpose is not simply to report the highest score. Each record explains the problem, evaluation criteria, alternatives considered, evidence, trade-offs, and conditions that would cause the decision to be revisited.

## Decision register

| ID | Decision area | Current position | Evidence |
|---|---|---|---|
| [ADR-001](adr-001-digitization.md) | Handwritten-digit recognition for the digitisation pipeline | Random Forest retained as a prototype component; not approved for unattended processing | 89.1% accuracy on 1,000 test images; weaker results for digits 5, 6 and 8 |
| [ADR-002](adr-002-chemistry.md) | Binary brew-quality classification using chemical measurements | SVC is the selected candidate, but the reported log-loss comparison requires correction before it can be treated as validated evidence | Reported baseline accuracy 97.05%, tuned accuracy 97.23%; reported log-loss 1.020245 to 0.9564801 |
| [ADR-003](adr-003-crop-model.md) | Crop recommendation across eight crop classes | SVM is the provisional choice under the recorded cross-validation selection rule; deployment is not justified by current performance | 5-fold stratified CV mean accuracy 0.4519; held-out test accuracy 0.4695 |

## How to read these records

Each ADR follows the same structure:

1. **Status** — whether the decision is proposed, accepted for a limited purpose, or superseded.
2. **Context** — the problem and constraints.
3. **Decision criteria** — what mattered before reviewing model results.
4. **Options considered** — including alternatives not selected.
5. **Decision** — the selected approach and evidence.
6. **Consequences** — benefits, risks, operational requirements, and reversal conditions.

## Figures

Place exported, readable figures in `figures/` and reference them from the relevant ADR using relative paths, for example:

```markdown
![Digit classifier confusion matrix](../figures/adr-001-digit-confusion-matrix.png)
```

Recommended figures to export from the notebooks:

- `adr-001-digit-confusion-matrix.png` — confusion matrix for the digit classifier.
- `adr-002-svc-baseline-vs-tuned.png` — a corrected comparison of baseline and tuned SVC metrics. Do not publish the current log-loss comparison as validated until the scoring issue described in ADR-002 is fixed and the evaluation is rerun.
- `adr-003-classifier-cross-validation.png` — five-fold CV mean accuracy and standard deviation for the five classical classifiers.
- `adr-003-neural-network-training-curves.png` — neural-network training and validation accuracy/loss curves.
- `adr-003-classification-report.png` — optional readable visualisation of the selected SVM's per-class performance.

Do not add raw datasets, database files, compressed source data, trained model binaries, or notebook files to this folder. Keep the repository focused on decision evidence and documentation.

## Evidence and limitations

The figures and metrics in these records are taken from the supplied course notebooks and their stated expected outputs. They have not been independently reproduced from the underlying datasets in this documentation package. Where the notebook's evaluation method is questionable or mixes evaluation protocols, that limitation is stated rather than hidden.

## Scope

These records document educational case-study decisions. They do not establish that any model is production-ready, validated for real farms, or safe to make high-impact agricultural decisions without human review.

