# Parser Registry — Maji Ndogo Weather Messages

## 1. Purpose

The weather parser converts raw station messages into structured observations that can be aggregated into station-level features and joined to downstream agricultural analysis. Each message should yield a reading category, a timestamp, and one numeric measurement where the message is recognized and valid.

The supplied notebook reports 1,843 messages across five weather stations, three measurement categories, two languages and thirteen message formats.

## 2. Format registry

**Important inventory caveat:** the notebook states that there are thirteen formats, but its visible format table provides ten concrete examples (three temperature, four rainfall and three pollution). The other three variants are not described in the supplied notebook text. Do not invent them. Inspect the original message data and add their exact examples before declaring this registry exhaustive.

| Category | Language | Example message | Extracted value | Documented behavior / edge cases |
|---|---|---|---|---|
| Temperature | English | `Temp. Reading [2023-05-23 09:41:36]: Current 14.53 C.` | Timestamp `2023-05-23 09:41:36`; temperature `14.53` °C | Supports a space before `C` and a terminal period. |
| Temperature | English | `Temperature Read at [2022-01-08 02:54:10]: 12.75C.` | Timestamp; temperature `12.75` °C | Supports no space before `C`. |
| Temperature | Chinese | `【2022-01-04 21:47:48】温度感应: 现在温度是 12.82C.` | Timestamp; temperature `12.82` °C | Timestamp is enclosed in full-width brackets; temperature value ends in `C`. |
| Rainfall | English | `Weather Update: As of 2022-08-29 06:44:16, rainfall stands at 1917.49mm.` | Timestamp; rainfall `1917.49` mm | Supports no space before `mm`. |
| Rainfall | English | `Rain Sensor (2023-03-12 22:57:18): 854.28 mm precipitation detected.` | Timestamp; rainfall `854.28` mm | Supports a space before `mm`. |
| Rainfall | Chinese | `2022-05-13 01:35:33 雨量警告: 764.08 mm.` | Timestamp; rainfall `764.08` mm | Chinese category marker; value followed by a space and unit. |
| Rainfall | English | `2022-01-13 00:30:34, Detected 862.52 mm rainfall in the last 24 hours.` | Timestamp; rainfall `862.52` mm | Timestamp appears as a plain prefix rather than in brackets. |
| Pollution | English | `Air Quality (2022-09-26 16:17:27): Pollution at 0.06.` | Timestamp; pollution index `0.06` | Value follows the phrase “Pollution at”. |
| Pollution | English | `Pollution Index on 2022-12-08 06:49:18 = 0.26.` | Timestamp; pollution index `0.26` | Value follows an equals sign. |
| Pollution | Chinese | `环境监测报告: 2022-10-25 11:53:44, Air Quality Index = 0.18.` | Timestamp; pollution index `0.18` | Chinese report prefix with English “Air Quality Index” label. |

## 3. Extraction contract

| Field | Expected type | Meaning | Missing / unrecognized behavior |
|---|---|---|---|
| `type` | string | `temperature`, `rainfall`, `pollution` or `unknown` | Non-string, blank or unmatched message is classified as `unknown`. |
| `timestamp` | string or null | `YYYY-MM-DD HH:MM:SS` | Returns `None` if no timestamp is found. |
| `Temperature` | float or null | Celsius reading | Returns `None` for non-temperature messages or unparsable values. |
| `Rainfall` | float or null | Rainfall in millimeters | Returns `None` for non-rainfall messages or unparsable values. |
| `Pollution` | float or null | Pollution / air-quality index | Returns `None` for non-pollution messages or unparsable values. |

The timestamp parser is independent of the message language because it looks for the same numeric date-time representation. Category detection relies on language-specific markers. Measurement extraction relies on category-specific textual structure and units.

The notebook's pollution extractor explicitly includes signed values, and its example test includes `-0.04`. The temperature and rainfall extractors also accept a leading minus sign. The notebook's registry prompt specifically calls out negative pollution values and spacing before units as edge cases to document and test.

## 4. Unknown-message behavior and monitoring canary

A message that does not match a known category is assigned `unknown`. For recognized categories, extraction functions return `None` when the message does not satisfy the expected numeric pattern. The station aggregation uses group means, which ignore missing numeric values by default.

**Operational risk:** this can fail quietly. A new firmware format may increase `unknown` classifications or produce missing measurement values without stopping the pipeline.

Monitor at minimum:
- Count and percentage of `unknown` messages per station and over time.
- Count of missing extracted values by category and station.
- Sudden shifts in category distribution.
- The number of messages received versus the number successfully parsed.

The notebook's expected type counts are 625 rainfall, 611 temperature and 607 pollution messages (1,843 total). These are a reference baseline from the notebook, not a universal alert threshold. Investigate any unexplained change from the current validated baseline.

## 5. Procedure for adding format fourteen

1. Capture several raw examples from the affected station, including valid and malformed messages. Preserve the original message strings.
2. Confirm the language, category, timestamp location, unit, decimal convention and any optional whitespace or punctuation.
3. Add the example and expected parsed output to this registry.
4. Add tests for the new format, plus negative tests: wrong category, missing timestamp, missing numeric value, unexpected unit, blank input and non-string input.
5. Verify classification, timestamp extraction and the category-specific measurement extraction independently.
6. Re-run the full message corpus. Compare `unknown` counts and missing-value counts by station and category with the prior baseline.
7. Rebuild the five-station aggregate and inspect plausible ranges and row counts.
8. Only then accept the new format into the production-facing parser version.

## 6. Ranked known risks

1. **Unlisted format variants:** the supplied notebook says thirteen formats but documents only ten concrete examples. Complete the inventory from raw messages.
2. **Silent extraction loss:** unknown or malformed messages can become `None` values and disappear from group means.
3. **Keyword overlap / classification order:** category matching depends on keyword rules and their order; new firmware vocabulary can cause misclassification.
4. **Numeric plausibility:** successful extraction does not prove a value is physically plausible. Add range and unit validation before operational use.
5. **Language expansion:** a third language or new vendor vocabulary may fail classification before timestamp extraction fails.

## 7. Evidence

- ![Classified message counts](figures/fig-a1-type-counts.png)
- ![Five-station weather feature table](figures/fig-a2-weather-station-table.png)

These visuals are recreated from the notebook's expected-output blocks, not captured screenshots of a live run. Re-run against the original data before treating them as independently reproduced evidence.

