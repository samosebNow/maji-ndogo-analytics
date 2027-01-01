# Maji Ndogo Crop Yield Prediction

## Development Log

This log records the first modelling version documented in the available notebook, *Understanding the Yield — Part A*. It is a rainfall-only baseline for predicting `Standard_yield` from the Maji Ndogo farm survey.

## v0.1 — Rainfall-only linear regression baseline

### Hypothesis

Rainfall is an important agricultural input, so annual rainfall may have a measurable relationship with crop yield. Before introducing several predictors, a simple linear regression can establish how much predictive information rainfall provides on its own.

### Change

Built a simple linear regression model using:

- **Predictor:** `Rainfall`
- **Target:** `Standard_yield` (normalized from 0 to 1)
- **Algorithm:** scikit-learn `LinearRegression`

The notebook also explored the Pearson correlation between `Ave_temps` and `Standard_yield`, evaluated the rainfall model on the full dataset, used an 80/20 train-test split (`random_state=42`), and calculated test residuals.

### Result

The full-dataset evaluation was:

| Metric | Result |
|---|---:|
| R² | 0.0015379401 |
| MAE | 0.0876695936 |
| MSE | 0.0124791165 |
| RMSE | 0.1117099658 |

The held-out test evaluation was:

| Metric | Result |
|---|---:|
| R² | 0.0000480629 |
| MAE | 0.0899899139 |
| MSE | 0.0133247857 |
| RMSE | 0.1154330357 |

The full-data fitted line had a slope of approximately `0.0000087731` and an intercept of approximately `0.52386035`.

![Rainfall against standardized yield with fitted regression line](figures/fig-02-rainfall-yield-regression.png)

The Pearson correlation between average temperature and standardized yield was approximately `0.006786`, indicating almost no linear association in this dataset.

![Average temperature against standardized yield](figures/fig-01-temperature-yield-correlation.png)

### Diagnosis

The full-dataset R² of approximately 0.00154 means rainfall explains only about 0.15% of the variation in normalized yield. The held-out test R² is even closer to zero. Therefore, rainfall alone has almost no useful predictive power for this target.

The test-set mean residual was approximately `0.007188`, while the residual standard deviation was approximately `0.115209`. A mean residual close to zero indicates little overall average bias; it does not mean individual predictions are accurate.

![Actual versus predicted standardized yield on the held-out test set](figures/fig-03-test-actual-vs-predicted.png)

![Distribution of held-out test residuals](figures/fig-04-test-residual-distribution.png)

### Decision

Keep v0.1 as the baseline for comparison, but do not use it for operational crop-yield forecasting. The near-zero R² shows that a single rainfall predictor is insufficient.

The next experiment should test whether a broader feature set—including soil, environmental, crop, location, and farm-management variables—improves predictive performance. That work belongs in a separately documented version after its notebook has been completed and evaluated.

## Current development status

Only v0.1 is documented here because the available crop-yield source is Part A. Multiple linear regression, regularization, model persistence, and deployment results are not claimed in this log.

