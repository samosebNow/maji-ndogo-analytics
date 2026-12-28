# Shamba Ndogo — Recommendation Engine: Delivery Brief

**To:** Zuri Kamanzi, Programme Lead  
**From:** Samwel Samwel  
**Decision focus:** Recommendation architecture, evaluation evidence, and next validation steps

## 1. The ask

Build two recommendation methods for Shamba Ndogo: one that can recommend a newly certified seed variety before farmers have rated it, and another that can estimate a farmer's likely rating once enough rating history exists. The programme needs both because the methods rely on different evidence and fail in different situations.

## 2. The number and its baseline

The notebook reports a collaborative-filtering RMSE of **0.4448**, compared with **0.8633** for a global-mean baseline. On the reported evaluation, the collaborative model's prediction error is lower by about 48.5% relative to the baseline.

RMSE measures the typical size of prediction errors, with larger errors penalized more heavily. The comparison is more informative than quoting 0.4448 alone: the collaborative model performed better than predicting the overall average rating. However, this is a preliminary notebook result, not yet a production-grade performance claim. The current evaluation predicts held-out ratings while retaining the full utility matrix, including those ratings, and the baseline is calculated on the first 10,000 rows of the ratings table rather than the same held-out pairs. That makes the comparison vulnerable to information leakage and a non-matched test sample. We should not present the 48.5% reduction as independently validated production performance until the evaluation is corrected.

![Collaborative filtering RMSE and global-mean baseline](figures/recommender_rmse_baseline.png)

## 3. How the two engines work

**Content-based engine.** This engine recommends varieties based on what each variety is: its agronomic traits, breeder, trial agronomists, trait keywords, and sufficiently common farmer tags. The notebook combines these fields into a text record, converts the records into TF-IDF vectors, and uses cosine similarity to find varieties with similar metadata. The trait-overlap check provides an additional sanity check by measuring the Jaccard overlap between the query variety's traits and the recommended varieties' traits. Because the method uses catalog and registry information rather than farmer ratings, it can return recommendations as soon as a new variety has usable metadata.

**Collaborative engine.** This engine recommends from what farmers have rated. The notebook selects the 200 most active farmers and the 100 most-rated varieties to build a 200-by-100 farmer–variety matrix; 71.78% of its cells are missing. It mean-centres each farmer's observed ratings, compares farmers using cosine similarity, and predicts an unseen rating from the ratings of similar farmers who have rated that variety. Its value is that it can learn preference patterns from actual farmer behaviour rather than relying only on declared variety attributes.

## 4. Where each engine breaks — and the handoff

**Collaborative filtering fails at item cold start.** A newly certified variety can have complete agronomic metadata but no farmer ratings. With no rating history for that item, the collaborative engine has no evidence from which to estimate how the farmer community responds to it. The notebook's cold-start example demonstrates this: collaborative recommendations are unavailable for the unrated variety, while the content engine can still return similar varieties from metadata.

**Content-based filtering has a different limitation.** It can only compare what has been recorded in the variety metadata and tags. It may overemphasize varieties that look similar on paper, repeat the same type of recommendation, or miss combinations of farmer preferences that are not represented in the metadata. Where farmer rating history is sufficiently available, collaborative filtering can capture preference patterns that the content description does not encode.

**Proposed routing rule:** when a variety has no usable rating history, use content-based recommendations. As rating coverage grows, use collaborative predictions where there is sufficient overlap and stable evaluation evidence. Keep the content-based method as a fallback for new or sparsely rated varieties. Do not switch solely because a fixed number of ratings has been reached; define and test a minimum coverage rule using validation data before production rollout.

![Cold-start comparison](figures/cold_start_comparison.png)

## 5. What we would tell the Ministry's auditors

The reported results depend on deliberate scope choices:

- **Collaborative matrix scope:** the notebook keeps the 200 most active farmers and 100 most-rated varieties, rather than evaluating the full 2,200-by-2,500 catalogue-wide space. The resulting 0.4448 RMSE describes this restricted, high-activity subset; it should not be generalized to all farmers and all certified varieties.
- **Content metadata construction:** breeder names and trial agronomist names are joined into single tokens; only the first five trial agronomists are retained; and tags appearing fewer than five times across the dataset are discarded. These choices reduce noise and control the vocabulary, but they also omit some potentially useful information.
- **Evaluation design:** the current notebook's held-out-rating calculation uses the full utility matrix to make predictions, so the held-out values remain available to the prediction process. In addition, the global-mean baseline is calculated on the first 10,000 rating rows, not on exactly the same held-out observations. The headline comparison is therefore provisional and must be rerun using a leakage-free split and a baseline evaluated on the identical test pairs.

These are not footnotes to hide. They define what the current result can and cannot support. The next release should report the corrected test-set RMSE, the baseline on the same test set, coverage (the share of farmer–variety pairs for which a personalized prediction can be made), and performance broken down by rating-history level.

## 6. Next

1. Rebuild evaluation so held-out ratings are removed before similarity and prediction calculations; compare both models on the same test pairs.
2. Run sensitivity checks on key settings: number of neighbours (`top_k`), matrix size (farmer and variety cut-offs), and minimum tag frequency. Record RMSE, coverage, and recommendation overlap for each setting. No sensitivity results are included in the supplied notebook, so none are claimed here.
3. Test routing thresholds for the handoff between content-based and collaborative recommendations using a time-aware or otherwise leakage-free validation design.
4. Pilot with a limited group of users and monitor recommendation acceptance, repeat usage, and outcomes—not just offline prediction error.

**Decision requested:** approve a corrected evaluation and sensitivity-analysis pass before using the current RMSE comparison as a public performance claim or deploying the engine at programme scale.

---

*Technical note: RMSE, baseline, matrix dimensions, sparsity, and cold-start behaviour above are taken from the supplied notebook's expected outputs and implementation. The current code does not yet establish production readiness. Figure paths are export targets; rendered image assets were not included in the supplied files.*

