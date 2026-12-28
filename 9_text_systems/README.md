# The Language of the Land: Bilingual Text Processing & Agricultural NLP

> **Module handover | Maji Ndogo Ministry of Agriculture (simulated case study)**

This module demonstrates two ways to turn unstructured agricultural text into structured data: a rule-based parser for bilingual weather-station messages and an NLP classifier that estimates whether a field has a recorded pest diagnosis from officer observation tags.

This is an educational portfolio case study. Maji Ndogo is a simulated environment; this system is not deployed operational software.

## What this module contains

| Deliverable | Purpose |
|---|---|
| [Parser registry](parser_registry.md) | Message families, extraction behavior, unknown-message handling and maintenance procedure |
| [Classifier dossier](classifier_dossier.md) | NLP pipeline, reported evaluation, design trade-offs, failure modes and roadmap |
| [Figures](figures/) | Recreated evidence visuals based on the notebook's expected-output blocks |

## Part A — Weather message parsing

The notebook describes 1,843 weather messages from five stations, covering temperature, rainfall and pollution. Messages use English and Chinese templates. The parser classifies each message, extracts a timestamp and the relevant numeric reading, then aggregates mean readings by station.

![Weather message type counts](figures/fig-a1-type-counts.png)

The reported output is a five-row station feature table with mean temperature, rainfall and pollution values:

![Five-station weather table](figures/fig-a2-weather-station-table.png)

## Part B — Agricultural text classification

Field observation tags are aggregated by field, cleaned and normalized, then represented with TF-IDF features for a Logistic Regression classifier. The target is whether the formal issue labels include `Pest`.

The notebook's expected evaluation reports **0.9467 accuracy** on 2,400 test observations. However, Pest recall is **0.81**: approximately 19% of Pest-positive test cases are missed by this evaluation. This is not safe as a standalone diagnostic system.

![Classifier metrics](figures/fig-b1-classifier-metrics.png)

The notebook also explores unigram and bigram counts. The most frequent bigrams include `weeding overdue`, `thistle border` and `pigweed spreading`.

![Top field observation bigrams](figures/fig-b2-top-bigrams.png)

## Evidence and reproducibility note

The figures in this folder are **recreated from values printed in the notebook's expected-output sections**. They are not screenshots of a live notebook execution, and the notebook itself was not re-run here because its source data CSV files were not included with the supplied `notebook.py`. Before presenting these as independently reproduced results, run the notebook with the original CSV inputs and replace or verify each figure against the live outputs.

## Important limitations

- The parser documentation in the supplied notebook names thirteen message formats but explicitly illustrates ten examples. The remaining three format variants must be confirmed against the original message data before claiming a complete format-by-format inventory.
- The classifier uses observation tags only. A field without usable tags has no meaningful text signal for this model.
- Pest recall of 0.81 means false negatives remain material; an agronomist must retain decision authority.
- The preprocessing function removes characters outside `a-z`; the documented pipeline is therefore not a multilingual text classifier even though the weather parser handles English and Chinese messages.
- The notebook reports a single stratified 80/20 split. It does not provide cross-validation, confidence intervals, calibration, external validation or a confusion matrix.
- Top coefficient words are interpretable clues, not proof that the model has learned a robust causal or generalizable concept.

## Suggested reading order

1. Read this page for scope and headline evidence.
2. Read [parser_registry.md](parser_registry.md) before changing message parsing.
3. Read [classifier_dossier.md](classifier_dossier.md) before retraining or using the classifier.
4. Review the figure captions and limitations before reusing any reported result.

## Technology

Python, pandas, regular expressions, NLTK, scikit-learn, TF-IDF, Logistic Regression, Matplotlib, and Marimo.

