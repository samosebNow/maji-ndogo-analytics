# Model Card — Maji Ndogo Rainfall Baseline

## 1. Model details

- **Model name:** Maji Ndogo Rainfall-Only Crop Yield Baseline
- **Version:** v0.1
- **Algorithm:** Simple linear regression
- **Implementation:** scikit-learn `LinearRegression`
- **Feature count:** 1
- **Input feature:** `Rainfall`
- **Prediction target:** `Standard_yield`, a normalized crop-yield score from 0 to 1
- **Regularization:** None
- **Feature selection:** No selection procedure; rainfall is the single predictor used for this baseline.

## 2. Intended use

This model is an educational and exploratory baseline. It demonstrates how a single environmental variable performs when used to predict normalized crop yield.

It is useful for comparing later models that introduce additional predictors. It is **not suitable** for making farm-level yield forecasts, advising farmers on input purchases, allocating agricultural resources, or informing policy decisions. Its predictive performance is too weak for those uses.

## 3. Training data

The model was developed using the Maji Ndogo farm survey data loaded from a SQLite database. The notebook joins:

- `geographic_features`
- `weather_features`
- `soil_and_crop_features`
- `farm_management_features`

The notebook's cleaning steps include correcting the `Annual_yield` / `Crop_type` column-name swap, converting elevation to absolute values, standardizing selected crop-name spelling variants, and dropping rows with missing values.

The baseline uses only `Rainfall` as its input and `Standard_yield` as its target. Although other environmental, soil, farm, and geographic fields exist in the dataset, they are not included in this model.

## 4. Performance

The model was evaluated on the full dataset and on a held-out test set created with an 80/20 split and `random_state=42`.

| Metric | Full dataset | Held-out test set |
|---|---:|---:|
| R² | 0.0015379401 | 0.0000480629 |
| MAE | 0.0876695936 | 0.0899899139 |
| MSE | 0.0124791165 | 0.0133247857 |
| RMSE | 0.1117099658 | 0.1154330357 |

The results show negligible explanatory and predictive performance. The held-out test R² is effectively zero.

![Held-out test set: actual versus predicted standardized yield](figures/fig-03-test-actual-vs-predicted.png)

## 5. Limitations

- The model uses only rainfall, while crop yield may be associated with many environmental, soil, crop, geographic, and management factors.
- The R² values are close to zero, so rainfall alone explains almost none of the observed variation in normalized yield.
- The model assumes a linear relationship between rainfall and standardized yield.
- `Standard_yield` is a normalized score, not a direct tonnes-per-hectare prediction.
- The notebook does not establish performance on future seasons or independent regions.
- The model has not been validated for operational use.
- Residuals have a near-zero mean, but their spread remains substantial; low average bias does not imply accurate individual predictions.

## 6. Deployment notes

This baseline should not be deployed for real-world forecasting. The notebook documents model fitting and evaluation, but does not document a production inference pipeline, serialized model artifact, API, monitoring process, or deployment validation.

Before any deployment is considered, a stronger model would need to be developed and evaluated using additional predictors, a reproducible preprocessing pipeline, appropriate validation data, and monitoring for changes in data quality and model performance.

