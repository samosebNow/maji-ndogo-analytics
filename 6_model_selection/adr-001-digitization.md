# ADR-001: Random Forest for Handwritten-Digit Recognition

- **Status:** Accepted for prototype evaluation only; not approved for unattended digitisation.
- **Date:** 2026-12-28
- **Decision owner:** Data Science project team

## Context

The digitisation pipeline needs a component that can recognise handwritten digits from scanned form images. A wrong digit can change a farmer's recorded information, so overall accuracy alone is not enough to establish that automatic processing is safe.

The notebook uses a calibration dataset of 5,000 training images and 1,000 test images. Each image is represented as a 28 × 28 grayscale image, flattened into 784 features and normalised. The selected model is a Random Forest with 20 trees and `random_state=42`.

The notebook reports **89.1% test accuracy**. It also identifies digits **5, 6 and 8** as having the lowest F1-scores. The calibration images include rotation and shear distortions intended to approximate some of the challenges found in skewed or faded handwritten forms.

## Decision criteria

The criteria for this component are:

1. Recognition quality on unseen images.
2. Errors must be examined by digit, not hidden behind one overall accuracy score.
3. The model should be simple enough to reproduce and inspect.
4. The system must not silently convert uncertain predictions into trusted historical records.
5. Further validation must be possible using images representative of actual agricultural forms.

## Options considered

### Option A — Random Forest with 20 trees

- **Evidence:** 89.1% accuracy on the 1,000-image test set.
- **Strength:** A compact baseline ensemble with a clear, reproducible configuration.
- **Weakness:** Errors remain, with digits 5, 6 and 8 identified as weaker classes.

### Option B — Increase the number of training images

The notebook proposes testing 10,000 and 30,000 training images against the current 5,000-image setup.

- **Potential benefit:** More training examples may improve generalisation.
- **Trade-off:** Training and evaluation take longer; improvement is not guaranteed and must be measured.

### Option C — Use a different model family

A different classifier or image-specific model could be evaluated if the Random Forest does not meet the required error tolerance.

- **Potential benefit:** May better capture visual patterns.
- **Trade-off:** No comparative evidence for another model family is provided in this notebook, so selecting one now would be speculation.

## Decision

Retain the 20-tree Random Forest as the **initial digit-recognition prototype**.

The 89.1% result is sufficient to justify further experimentation, but not sufficient to authorise unattended processing of historical agricultural records. The weaker performance on digits 5, 6 and 8 must be treated as a material risk because a small number of incorrect digits can corrupt downstream records.

## Consequences

### Positive consequences

- A working baseline is available with a simple, documented configuration.
- The confusion matrix and per-class report provide a starting point for targeted error analysis.
- The approach can be reproduced using the stated training configuration.

### Negative consequences and risks

- An 89.1% accuracy rate implies that errors remain on the test set.
- Performance on the calibration bank may not represent faded, damaged, or unusually written real-world forms.
- The weakest digit classes may create systematic data-quality problems.

### Operational requirements

- Route low-confidence or flagged predictions to human review.
- Test with representative scans of real forms before deployment.
- Record per-class precision, recall and F1, not accuracy alone.
- Compare larger training sets and alternative models using the same held-out evaluation set.
- Preserve the original scanned record so corrections can be audited.

### Evidence that would reverse this decision

Reconsider the Random Forest if a reproducible comparison shows that another model materially improves class-level error rates, especially for digits 5, 6 and 8, without introducing unacceptable operational complexity. Also reconsider it if validation on representative real forms shows that the calibration-bank result does not transfer.

## Figure

Add the exported confusion matrix here:

`figures/adr-001-digit-classification-metrics.png`

![Per-digit classification metrics](figures/adr-001-digit-classification-metrics.png)

