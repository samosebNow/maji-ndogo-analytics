# Ministry of Agriculture: Provisional Planning Zones and Field Inspection Priorities

## Decision brief
The farm survey contains **5,654 fields** across five named regions. A Gaussian Mixture Model (GMM) was fitted to eight standardized environmental and farm variables: elevation, rainfall, average temperature, soil fertility, pH, pollution level, plot size, and standard yield. Latitude, longitude, and region names were excluded from clustering and retained for mapping and interpretation.

The resulting five clusters provide a practical planning segmentation. **They are not legal boundaries, cadastral boundaries, or a claim that the landscape naturally contains exactly five statistically optimal groups.** The five-component solution was retained because it is interpretable alongside the five named administrative regions. The model-selection evidence does not establish five as the statistical optimum.

## What the evidence says
![GMM model selection](figures/agricultural_zone_model_comparison.png)

Across component counts 2–8, BIC continued to fall as complexity increased, while silhouette scores remained modest and generally declined. This indicates overlapping environmental profiles rather than five cleanly separated natural zones. The Ministry should use the zones as a planning aid, not as a hard boundary for land classification.

![Field-level planning zones](figures/farm_fields_by_agricultural_zone.png)

The map places the model assignments at surveyed field coordinates. It shows the spatial distribution of assigned clusters; it does not prove that cluster edges are geographic boundaries.

## Regional planning snapshot
![Regional bubble map](figures/regional_field_counts_and_average_yield.png)

| Named region | Fields | Mean standard yield |
|---|---:|---:|
| Rural_Akatsi | 727 | 0.523 |\n| Rural_Amanzi | 259 | 0.518 |\n| Rural_Hawassa | 1,734 | 0.516 |\n| Rural_Kilimani | 2,020 | 0.532 |\n| Rural_Sokoto | 914 | 0.588 |\n
The regional view encodes approximate regional centroid by position, field count by bubble size, and mean standard yield by colour. It is a descriptive comparison, not a causal analysis of why yields differ.

## Inspection priority: uncertain assignments
![Assignment confidence distribution](figures/fields_requiring_on_site_verification.png)

Using the notebook's strict rule—maximum posterior membership probability **below 0.70**—the model flags **442 fields** for review. The full ordered list is in [`ministry_inspection_list.md`](ministry_inspection_list.csv), sorted from least certain assignment upward.

**How to use the list:** prioritize the lowest-confidence records for field verification. Confirm coordinates, survey records, and local conditions before changing a field's planning classification. A low maximum membership probability is a model-uncertainty signal; it does not by itself prove a physical boundary, bad data, or an incorrect field record.

## Cluster reference profiles
Means below are in the original units of the source dataset. Cluster numbers are model labels and should not be treated as permanent zone names.

| Cluster | Elevation | Rainfall | Avg. temp. | Soil fertility | pH | Pollution | Plot size | Standard yield |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 748.11 | 1573.41 | 13.52 | 0.67 | 4.93 | 0.18 | 2.20 | 0.65 |\n| 1 | 678.49 | 1110.91 | 13.28 | 0.61 | 5.56 | 0.51 | 2.76 | 0.46 |\n| 2 | 619.94 | 1296.06 | 13.26 | 0.60 | 5.60 | 0.21 | 10.46 | 0.54 |\n| 3 | 436.75 | 1606.18 | 13.21 | 0.65 | 6.09 | 0.06 | 2.67 | 0.49 |\n| 4 | 704.16 | 624.34 | 13.01 | 0.58 | 5.55 | 0.22 | 2.43 | 0.56 |\n
## Recommended operational use
1. Use the map and regional summary to plan broad inspection coverage.
2. Start field verification with the lowest-confidence records in the inspection list.
3. Record the inspector's verified location and environmental observations.
4. Revisit the model after verification; do not convert probabilistic clusters into fixed administrative boundaries without further evidence.

## Limitations
- The analysis is based on the supplied survey snapshot and the variables recorded in it.
- The five-component choice is operational, not a statistically proven optimum.
- Cluster membership describes similarity across the eight input features; it is not a causal explanation of yield.
- Coordinate plots show surveyed points only; no authoritative boundary polygons or road/access layers were supplied.

