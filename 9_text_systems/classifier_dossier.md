# Classifier Dossier — Agricultural Pest-Triage Text Model

## 1. Purpose and intended use

The extension service records free-text observation tags during field visits. This project tests whether those tags contain a useful signal for predicting whether the formal field issue labels include `Pest`.

The model is a **triage-support baseline**, not a diagnosis system. Its output should never replace an agronomist's inspection or decision.

## 2. Pipeline, step by step

### Plain-language view

Think of each field's observation tags as a short report card. The pipeline combines that field's tags into one document, cleans the words, converts the document into numbers, and learns which word patterns are associated with a Pest label in the training data.

### Pipeline flow

```text
Field observation tags             Formal field issue labels
          |                                    |
          v                                    v
Drop missing tags; lowercase       Select fieldId + issues
          |                                    |
          v                                    v
Group tags into one document       Mark Pest = 1, otherwise 0
          |                                    |
          v                                    |
Lowercase -> remove non-a-z -> tokenize       |
          |                                    |
Remove English stopwords and one-letter tokens|
          |                                    |
Lemmatize by default (or stem)                |
          |                                    |
          +----------------+-------------------+
                           |
                           v
                 Join on fieldId
                           |
                           v
              Stratified 80/20 split
                  random_state=42
                           |
             +-------------+-------------+
             |                           |
             v                           v
       Fit TF-IDF on train          Hold out test text
             |                           |
             v                           v
       Transform train             Transform test
             |                           |
             v                           |
       Logistic Regression <-------------+
             |
             v
      Evaluate on held-out test set
```

### Implementation details recorded in the notebook

1. Drop rows with missing `tag`, lowercase the remaining tag text and group tags by `fieldId`.
2. Join each field's tags into one space-separated document.
3. Preprocess: lowercase; remove non-alphabetic characters outside `a-z`; tokenize with NLTK; remove English stopwords and single-character tokens; apply WordNet lemmatization by default or Porter stemming when requested.
4. Build Bag-of-Words features with `CountVectorizer(max_features=500)`.
5. Explore bigrams with `CountVectorizer(ngram_range=(2, 2), max_features=200)`.
6. Merge the tag corpus with formal issues on `fieldId` using an inner join. Set `is_pest=1` if `Pest` appears in the pipe-separated `issues` labels, otherwise `0`.
7. Split using `test_size=0.2`, `random_state=42` and stratification on the target.
8. Fit `TfidfVectorizer(max_features=2000)` on training text only; transform the held-out test text with the fitted vectorizer.
9. Fit `LogisticRegression(max_iter=1000, random_state=42)` and evaluate predictions on the held-out test set.

The notebook's expected corpus contains 12,000 field documents. The source data loading section reports 15,000 field records and 119,173 tag records. The inner join means only fields represented in both the tag corpus and issue table contribute to model training/evaluation.

## 3. Evaluation — honest reading

The notebook's expected output reports the following results on a 2,400-row test set:

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| No Pest | 0.93 | 1.00 | 0.96 | 1,741 |
| Pest | 1.00 | 0.81 | 0.89 | 659 |
| Macro average | 0.97 | 0.90 | 0.93 | 2,400 |
| Weighted average | 0.95 | 0.95 | 0.94 | 2,400 |
| **Overall accuracy** |  |  | **0.9467** | **2,400** |

![Classifier metrics by class](figures/fig-b1-classifier-metrics.png)

### Three-sentence meeting summary

The notebook's reported TF-IDF plus Logistic Regression baseline achieved 94.67% accuracy on a stratified 2,400-row test set. However, Pest recall was 0.81, meaning roughly 19% of Pest-positive cases in that test set were missed, so accuracy alone overstates readiness for operational triage. The model may help prioritize review, but missed cases require human safeguards and further validation before field use.

### What the numbers mean in practice

- **Accuracy (94.67%)**: about 94.67% of all test predictions were correct. Because No Pest is the larger class, this number must not be used alone.
- **Pest precision (1.00)**: in this reported test set, every field predicted as Pest was actually Pest. This is a rounded reported value and needs confirmation from raw counts.
- **Pest recall (0.81)**: the model found about 81% of the Pest-positive test examples and missed about 19%. This is the key safety limitation if the model is used to prioritize agronomist visits.
- **Pest F1 (0.89)**: balances precision and recall; it does not remove the cost of false negatives.

The notebook reports Pest-associated top coefficient terms `borer`, `swarm`, `infestation`, `hole` and `pesticide`; No-Pest-associated terms include `runoff`, `pigweed`, `rot`, `yellowing` and `wilt`. These terms are interpretable and agronomically plausible, but they are **not proof** that the model has learned a robust generalizable signal. Coefficients can reflect dataset-specific correlations, label leakage or collection practices. External validation and error review are required.

## 4. Inherited design choices

| Choice | What it buys | What it costs | When a successor should revisit it |
|---|---|---|---|
| Lemmatization by default, stemming optional | More readable normalized tokens; stemming can be tested as an alternative | Lemmatization depends on language resources and may not normalize domain terms as expected | Compare both using the same split and evaluation protocol; revisit if domain vocabulary fragmentation or recall errors are observed |
| Feature caps: 500 unigrams, 200 bigrams, 2,000 TF-IDF terms | Bounds vocabulary size and computational cost | Potentially excludes rare but useful terms; selected vocabulary depends on corpus | Revisit when new tags arrive, vocabulary coverage drops, or validation performance plateaus |
| Tags-only input | Simple, low-cost model using data officers already collect | No signal for untagged fields; ignores weather, soil, crop, imagery and other context | Revisit when tag completeness is inadequate or additional validated features become available |
| Inner join by `fieldId` | Ensures each training example has both text and a formal issue label | Excludes fields missing either side; evaluation may not represent all fields | Report retained/excluded counts and assess whether missingness is systematic |
| Single stratified 80/20 split | Reproducible baseline and preserved class proportions | Performance estimate can vary with split; no uncertainty interval | Add cross-validation and a time- or geography-based external holdout before operational claims |

## 5. Failure modes and safeguards

### Untagged fields / cold start

The classifier depends on observation tags. A field with no usable tags cannot be reliably scored by this pipeline. Do not silently interpret an empty document as “No Pest.” Route missing-tag cases to the normal agronomist workflow and monitor tag coverage.

### False negatives

The reported Pest recall of 0.81 means roughly one in five Pest-positive test cases is missed. If the model is used to prioritize visits, a low score must not be treated as proof that a field is pest-free. Establish a human review path and measure false negatives by crop, geography, season and officer.

### Language and vocabulary mismatch

The preprocessing regex retains only `a-z` characters and uses English stopwords. Although Part A's weather parser handles English and Chinese message templates, Part B's tag classifier is not multilingual. Non-English tags or new local terminology may be stripped or poorly represented.

### Data and evaluation risks

The notebook shows a single random stratified split. It does not report temporal validation, geographic holdout, cross-validation, calibration, confidence intervals, subgroup metrics or confusion-matrix counts. The reported metrics are expected-output values from the notebook, not independently reproduced here.

## 6. Roadmap with measurable triggers

1. **Reproduce and audit the baseline first.** Run the notebook with the original CSV inputs; save the actual classification report, confusion matrix, class counts and preprocessing configuration. Verify that the reported 0.9467 accuracy and 0.81 Pest recall reproduce.
2. **Review false negatives.** Inspect missed Pest-positive cases with an agronomist. Categorize whether misses result from sparse tags, ambiguous wording, label quality, crop/season differences or preprocessing.
3. **Improve the baseline before changing model families.** Test stemming versus lemmatization, feature-cap sensitivity, class weighting and threshold selection. Select changes using Pest recall and precision together, not accuracy alone.
4. **Add stronger validation.** Use cross-validation and a time-based or geography-based holdout. Report recall by crop, region, season and tag-coverage level.
5. **Evaluate transformers only when evidence justifies the cost.** Trigger a transformer comparison if the tuned TF-IDF baseline's Pest recall plateaus below a stakeholder-agreed minimum on a representative holdout, or if multilingual/context-dependent tags become a material portion of the corpus. Compare a compact pretrained model against the baseline on the same split; measure Pest recall, precision, F1, calibration, latency, memory/GPU cost and performance by subgroup. Keep the TF-IDF model if the transformer does not produce a meaningful validated improvement.

## 7. Reproducibility and evidence

The figures here are recreated from the notebook's expected-output blocks. The original CSV inputs were not supplied with the provided Python notebook, so the notebook was not re-executed as part of this documentation build. Re-run the original notebook and verify all outputs before describing the results as independently reproduced.

## 8. Successor checklist

- [ ] Confirm all input files and data versions.
- [ ] Confirm field counts before and after joining the tag corpus to issue labels.
- [ ] Reproduce the stratified split and all reported metrics.
- [ ] Inspect false negatives with an agronomist.
- [ ] Check tag coverage, language and subgroup performance.
- [ ] Keep raw data, notebooks and fitted model artifacts out of this public documentation repository unless their publication is explicitly authorized.

