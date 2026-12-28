---
title: "Maji Ndogo Agricultural Zone Atlas"
edition: "First Edition"
version: "v1.0.0"
publication_date: "28 December 2026"
territory: "Maji Ndogo"
---

# Maji Ndogo Agricultural Zone Atlas

**First Edition · 28 December 2026 · Version 1.0.0**

## 1. Front matter

This atlas groups **5,654 agricultural fields in Maji Ndogo** using eight environmental and farm-level measurements: elevation, rainfall, average temperature, soil fertility, pH, pollution level, plot size, and standard yield. The groups were identified without using crop labels or administrative boundaries; they represent fields with similar measured profiles, not official geographic or political regions. The atlas is intended as a planning reference for agricultural analysts and decision-makers exploring differentiated field conditions, inspection priorities, and future service planning. This First Edition documents a four-zone statistical partition and its limitations; it does not prescribe crop suitability or prove that any zone is a naturally bounded territory.

## 2. How the zones were drawn

### The ruling

**This edition uses four zones (k = 4).** The inertia curve declines steadily without a sharp elbow, while the sampled silhouette score reaches 0.229 at k = 4 and improves only modestly at k = 5 (0.237); four zones are therefore a defensible compromise between profile separation and a manageable planning framework.

### Evidence and trade-off

K-Means was fitted to all 5,654 complete field records after standardizing the eight features. The model used `random_state=42` and `n_init=10`. Inertia fell from 45,232 at k = 1 to 27,339 at k = 4, then continued falling to 24,645 at k = 5. There is no unmistakable point where the curve becomes flat, so the elbow method does not dictate a unique answer (see Plate 2).

As a second diagnostic, silhouette scores were estimated on a reproducible 2,000-record sample. The score was 0.229 for k = 4 and 0.237 for k = 5. The small improvement at five clusters is real but not decisive; it must be weighed against the extra zone that planners would need to interpret and administer. A four-zone solution was retained for this edition.

The Ward-linkage dendrogram provides a structural view of how sampled fields merge (Plate 3). It was built from a 500-field sample, so it is supporting evidence rather than a full-data verdict. A different defensible cut exists: choosing five zones would give slightly stronger sampled silhouette separation and more granular profiles. The four-zone boundary is a practical analytical choice, not a discovered law of the landscape.

## 3. The Zone Plates

The values below are **cluster means in the original measurement units**. They describe the average profile of fields assigned to each cluster; they are not thresholds that every field in the zone meets.

### Zone 0 — Elevated, Drier Fields

Zone 0 contains **2,376 fields (42.0%)**. Its mean elevation is 699.78 and mean rainfall is 750.68, the lowest rainfall of the four zones. Average temperature is 13.04, soil fertility is 0.585, pH is 5.579, and pollution level is 0.205. Its mean plot size is 3.924 and standard yield is 0.548. The strongest distinguishing feature is the comparatively low rainfall combined with higher elevation; this profile alone does not establish drought risk or crop suitability.

**Distinguishing measurements**

| Measurement | Zone 0 mean |
|---|---:|
| Elevation | 699.78 |
| Rainfall | 750.68 |
| Average temperature | 13.038 |
| Soil fertility | 0.585 |
| Soil pH | 5.579 |
| Pollution level | 0.205 |
| Plot size | 3.924 |
| Standard yield | 0.548 |

See Plate 1 for the zone projection and Plate 5 for the relative feature profile.

### Zone 1 — Higher-Pollution, Lower-Yield Fields

Zone 1 contains **767 fields (13.6%)**. Its mean pollution level is 0.675, the highest of the four zones, while its mean standard yield is 0.422, the lowest. Mean rainfall is 1,130.76, elevation is 668.50, average temperature is 13.294, soil fertility is 0.612, pH is 5.460, and plot size is 3.938. The combination of the highest average pollution measurement and lowest average standard yield distinguishes this group. The association is descriptive; the clustering analysis does not show that pollution caused lower yield.

**Distinguishing measurements**

| Measurement | Zone 1 mean |
|---|---:|
| Elevation | 668.50 |
| Rainfall | 1,130.76 |
| Average temperature | 13.294 |
| Soil fertility | 0.612 |
| Soil pH | 5.460 |
| Pollution level | 0.675 |
| Plot size | 3.938 |
| Standard yield | 0.422 |

See Plate 1 for the zone projection and Plate 5 for the relative feature profile.

### Zone 2 — High-Rainfall, Higher-Yield Fields

Zone 2 contains **1,101 fields (19.5%)**. It has the highest mean rainfall (1,680.02), soil fertility (0.661), average temperature (13.686), and standard yield (0.642) among the four zones. It also has the highest mean elevation (742.81), the lowest mean pH (4.913), and a mean pollution level of 0.161. Its average plot size is 3.638, the smallest of the four zones. These measurements distinguish a higher-rainfall, more acidic average profile with the highest observed mean standard yield. The data do not identify a crop recommendation or establish why yield differs.

**Distinguishing measurements**

| Measurement | Zone 2 mean |
|---|---:|
| Elevation | 742.81 |
| Rainfall | 1,680.02 |
| Average temperature | 13.686 |
| Soil fertility | 0.661 |
| Soil pH | 4.913 |
| Pollution level | 0.161 |
| Plot size | 3.638 |
| Standard yield | 0.642 |

See Plate 1 for the zone projection and Plate 5 for the relative feature profile.

### Zone 3 — Lower-Elevation, High-Rainfall Fields

Zone 3 contains **1,410 fields (24.9%)**. Its mean elevation is 385.21, clearly lower than the other zone means, while mean rainfall is 1,627.78. It has the highest mean pH (6.276), the lowest mean pollution level (0.057), and the largest mean plot size (4.139). Mean soil fertility is 0.648, average temperature is 13.133, and standard yield is 0.488. Its distinguishing pattern is lower elevation, high rainfall, comparatively higher pH, and low average pollution. These averages do not establish a specific soil classification or crop suitability.

**Distinguishing measurements**

| Measurement | Zone 3 mean |
|---|---:|
| Elevation | 385.21 |
| Rainfall | 1,627.78 |
| Average temperature | 13.133 |
| Soil fertility | 0.648 |
| Soil pH | 6.276 |
| Pollution level | 0.057 |
| Plot size | 4.139 |
| Standard yield | 0.488 |

See Plate 1 for the zone projection and Plate 5 for the relative feature profile.

### Plate catalogue

**Plate 1 — t-SNE projection of fields by assigned agricultural zone.** Each point represents one field and colour indicates its K-Means assignment. The projection helps inspect local groupings; it is not a geographic map and its axes have no physical units.

![t-SNE projection of fields by assigned agricultural zone](plates/plate-01-field-map-tsne.png)

**Plate 2 — K-Means inertia across candidate zone counts.** The curve shows steadily decreasing within-cluster sum of squares and no sharp elbow, supporting a judgement-based choice rather than a uniquely determined k.

![K-Means inertia across candidate zone counts](plates/plate-02-zone-elbow.png)

**Plate 3 — Ward-linkage dendrogram for a 500-field sample.** The truncated tree summarizes how sampled field groups merge as the Ward distance increases; it is not a dendrogram of all 5,654 records.

![Ward-linkage dendrogram for a 500-field sample](plates/plate-03-sample-dendrogram.png)

**Plate 4 — Isolation Forest flags on the t-SNE projection.** Orange points are the 283 records flagged for review and blue points are the remaining records. Flags appear in several parts of the projection, with some local concentrations; this does not identify a particular faulty station or prove that flagged records are erroneous.

![Isolation Forest flags on the t-SNE projection](plates/plate-04-anomaly-overlay.png)

**Plate 5 — Relative zone feature profiles.** The heatmap expresses each zone's centroid as standard deviations from the overall feature mean, making cross-feature contrasts easier to compare.

![Relative zone feature profiles](plates/plate-05-zone-profile-heatmap.png)

## 4. The Anomaly Register

### Summary

The Isolation Forest flagged **283 of 5,654 fields (5.0%)** for inspection. The model was configured with `contamination=0.05` and `random_state=42`; therefore, the 5% flag rate is a modelling setting, not an independently measured prevalence of bad data.

The t-SNE overlay shows a **mixed pattern**. Flagged points are distributed across several parts of the projection, but there are also visible local concentrations. This supports prioritizing inspection of groups of nearby flagged records as well as individual records. It does not justify attributing the pattern to one miscalibrated station, nor does it distinguish measurement errors from genuine unusual environments. t-SNE preserves local neighbourhood structure imperfectly and must not be treated as a geographic map.

### Flag distribution by zone

| Zone | Fields assigned | Flagged fields | Flagged share within zone |
|---|---:|---:|---:|
| Zone 0 | 2,376 | 45 | 1.9% |
| Zone 1 | 767 | 91 | 11.9% |
| Zone 2 | 1,101 | 70 | 6.4% |
| Zone 3 | 1,410 | 77 | 5.5% |
| **Total** | **5,654** | **283** | **5.0%** |

Zone 1 has the highest flagged share (11.9%). This is a useful prioritization signal for quality-control review, not evidence that Zone 1's records are invalid. Inspection teams should first compare the 91 flagged Zone 1 records with original field forms and source measurements, checking units, transcription, field identifiers, and the provenance and calibration history of relevant instruments where available. They should then review flagged records in the other zones and compare any unusual values with neighbouring records and independent observations. A flagged record should be corrected only when evidence supports a correction; otherwise it should be retained and documented as a potentially genuine unusual field.

The first five flagged DataFrame row indices returned by the analysis are **15, 54, 78, 86, and 99**. These are row indices in the modelling table, not verified field identifiers. The complete row-index list is intentionally not published in this atlas.

## 5. Methodology Annex

### Data and features

The analysis joins the `geographic_features`, `weather_features`, `soil_and_crop_features`, and `farm_management_features` tables on `Field_ID`, selects eight numeric features, and drops rows with missing values. The resulting modelling table contains 5,654 rows and eight columns. No crop labels or administrative boundary labels were used to fit the clusters.

### Scaling and clustering

All eight features were standardized with `StandardScaler` before K-Means and hierarchical clustering so that measurements with larger numeric scales did not dominate distance calculations. K-Means was fitted with `random_state=42` and `n_init=10`. The four cluster centroids were calculated as means in the original feature units for interpretation.

### Selection of k

Inertia was evaluated for k = 1 through 10. Because inertia always decreases as k increases, it was interpreted through diminishing returns rather than as a standalone measure of the correct number of zones. Silhouette scores were estimated using a 2,000-row sample with a fixed random state; they are supporting diagnostics, not proof of natural boundaries. The final choice of four zones balances modest separation evidence and operational simplicity.

### Hierarchical clustering

The Ward-linkage dendrogram was calculated from a random sample of 500 fields (`random_state=42`) after standardization. It provides a view of the merge structure but cannot establish that the same hierarchy would appear identically in the full dataset.

### t-SNE

t-SNE was used to project the eight-dimensional standardized data into two dimensions for visual inspection. It is a visualization method that emphasizes local neighbourhood relationships. Distances between separated groups, cluster sizes on the map, and the orientation of the axes must not be interpreted as real-world geographic distances, areas, or directions.

### Anomaly detection

Isolation Forest was fitted to the unscaled eight-feature table with `contamination=0.05` and `random_state=42`. The contamination setting requests that approximately 5% of records be labelled anomalous. A flag means that a record is unusual relative to the modelled data; it does not prove a sensor failure, data-entry error, or other defect.

### Interpretation and use limitations

- These are **model-defined similarity groups**, not natural, legal, or surveyed geographic regions.
- The supplied modelling features do not provide coordinates or administrative boundaries; the t-SNE projection cannot be used to locate a field on the ground.
- Cluster centroids are averages. Individual fields may differ substantially from their zone's average profile.
- Descriptive associations between pollution, soil measurements, and standard yield do not establish causation.
- The atlas does not validate crop suitability, irrigation feasibility, profitability, or intervention impact. Those decisions require additional agronomic, spatial, and operational evidence.
- The anomaly list is a screening aid. Human review and source-record verification are required before changing or excluding data.

## Publication record

| Item | Value |
|---|---|
| Publication | Maji Ndogo Agricultural Zone Atlas |
| Edition | First Edition |
| Version | v1.0.0 |
| Published | 28 December 2026 |
| Zones | 4 |
| Fields analysed | 5,654 |
| Features | 8 |
| Anomaly flags | 283 (5.0% configured contamination) |

