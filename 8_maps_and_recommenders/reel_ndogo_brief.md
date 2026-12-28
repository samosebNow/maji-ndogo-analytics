# Shamba Ndogo: Variety Recommendation Engine — Programme Lead Brief

## Executive summary
The prototype combines two complementary approaches: content-based filtering uses variety attributes to identify similar varieties, while collaborative filtering uses patterns in farmer ratings to estimate likely preferences. This matters because a newly certified variety may have useful agronomic metadata before it has accumulated meaningful farmer ratings.

## Content-based recommendations
The content pipeline combines variety traits, breeder, the first five trial agronomists, agronomic keywords, and farmer tags used at least five times across the tag dataset. It converts this text into a TF-IDF matrix and ranks varieties using cosine similarity. The resulting matrix contains **2,500 varieties and 391 terms**.

![Cold-start content recommendations](figures/crop_variety_recommendations_with_limited_rating_data.png)

The illustrated variety, **Dawn Millet of Sokoto (1991)**, has only **2 recorded ratings** and is not represented in the selected collaborative-filtering matrix. The content-based pipeline can still return similar varieties from metadata. This demonstrates a metadata-based fallback for sparse or absent collaborative coverage; it does not establish that the recommendations improve farmer outcomes.

## Collaborative filtering and evaluation
The original notebook builds a **200 × 100** farmer–variety utility matrix using the most active farmers and most-rated varieties. The full-data version has **71.8% missing cells**, illustrating the sparsity challenge.

The original notebook's reported RMSE comparison should **not** be presented as a valid performance claim: the held-out ratings remained in the utility matrix used to calculate predictions, and the global-mean baseline was computed on a different set of rating rows. That comparison is not an apples-to-apples test.

A revised evaluation was run using a per-farmer holdout, a utility matrix built only from training ratings, and the same held-out pairs for both the neighbour model and the training-set global-mean baseline:

![Leakage-free RMSE comparison](figures/recommendation_accuracy_vs_simple_average.png)

- Held-out rating pairs evaluated: **1,050**
- Train-only user-neighbour RMSE: **0.833**
- Train-only global-mean baseline RMSE: **0.872**
- Selected train-only matrix sparsity: **77.1%**

On this split, the neighbour model is **better** than the global-mean baseline. Treat this as a prototype evaluation, not production validation. Coverage is limited to held-out pairs whose farmers and varieties are represented in the selected matrix.

## Recommendations before deployment
1. Preserve the train/test separation in every model-building step; never expose held-out ratings to similarity calculations or prediction.
2. Evaluate the content-based and collaborative methods separately and then test a hybrid policy.
3. Report coverage alongside RMSE, including the share of farmers and varieties for which a prediction is available.
4. Test sensitivity to the top-200 farmer / top-100 variety cutoffs, neighbour count, and tag-frequency threshold.
5. Validate recommendations with agronomists and farmer feedback before using them for seed-distribution or planting decisions.

## Limitations
- Farmer ratings measure reported satisfaction, not necessarily measured yield or agronomic suitability.
- The content model depends on the quality and completeness of variety metadata and farmer tags.
- The collaborative model excludes many farmers and varieties through its top-N matrix design.
- The revised evaluation is a single reproducible holdout, not temporal validation or a live pilot.


