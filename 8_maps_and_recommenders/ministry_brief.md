# Ministry of Agriculture — Agricultural Zone Map and Field Inspection Brief

**Prepared for:** Ministry of Agriculture, Maji Ndogo  
**Client contact:** Sanaa Lewis  
**Prepared by:** Samwel Samwel  
**Engagement:** Agricultural zone mapping and boundary-field inspection planning  
**Status:** Portfolio case study using the Maji Ndogo training dataset

## 1. The request

The Ministry needed a practical way to connect its farm-survey records with a map that planners and district teams could use. In particular, the Ministry wanted to see which fields shared similar environmental and farm-management conditions, where those groups were located, and which fields were difficult to assign confidently to one zone.

The analysis used 5,654 farm-field records assembled from four survey database tables. It was designed to support planning and identify fields for further inspection. It does not replace field verification or establish legal land boundaries.

## 2. What the map shows

The analysis groups the fields into five working agricultural zones. Each zone is described using average values for eight measures: elevation, rainfall, average temperature, soil fertility, soil pH, pollution level, plot size, and standard yield. The profiles below are rounded notebook reference outputs; cluster numbers are model labels, not official zone names.

| Working zone | Elevation | Rainfall | Average temperature | Soil fertility | pH | Pollution | Plot size | Standard yield |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Zone 0 | 748.11 | 1,573.41 | 13.52 | 0.67 | 4.93 | 0.18 | 2.20 | 0.65 |
| Zone 1 | 678.49 | 1,110.91 | 13.28 | 0.61 | 5.56 | 0.51 | 2.76 | 0.46 |
| Zone 2 | 619.94 | 1,296.06 | 13.26 | 0.60 | 5.60 | 0.21 | 10.46 | 0.54 |
| Zone 3 | 436.75 | 1,606.18 | 13.21 | 0.65 | 6.09 | 0.06 | 2.67 | 0.49 |
| Zone 4 | 704.16 | 624.34 | 13.01 | 0.58 | 5.55 | 0.22 | 2.43 | 0.56 |

The profiles suggest useful differences for planning. For example, Zone 0 combines relatively high rainfall with lower average pH; Zone 2 has the largest average plot size; and Zone 1 has the highest average pollution measure and the lowest average standard yield in these reference profiles. These are averages across grouped fields, not descriptions that apply to every farm in a zone.

The regional summary gives a second planning view. The notebook reference results contain five named locations:

| Survey location | Fields | Mean standard yield |
|---|---:|---:|
| Rural_Akatsi | 727 | 0.523 |
| Rural_Amanzi | 259 | 0.518 |
| Rural_Hawassa | 1,734 | 0.516 |
| Rural_Kilimani | 2,020 | 0.532 |
| Rural_Sokoto | 914 | 0.588 |

Rural_Sokoto has the highest mean standard yield in this summary, while Rural_Kilimani contains the largest number of surveyed fields. These observations can help direct questions for local teams; they do not explain why the differences exist.

![Regional field-count and mean-yield summary](figures/regional_bubble_map.png)

## 3. How the zones were drawn

Fields were grouped using eight environmental and farm-management measures. Their latitude, longitude, and named location were kept out of the grouping calculation. This means the model formed groups from field conditions first, and the map was then used to see where those groups appeared.

The analysis retained five working zones because the Ministry's planning structure has five named administrative regions and the five-zone result is easier to organize and explain within that structure. The statistical checks did not identify five as the uniquely best answer: across the tested range of two to eight components, the Bayesian Information Criterion continued to fall as more components were added, while the silhouette score declined. We therefore treated five as an operational choice for this planning exercise, not as proof that nature divides neatly into five separate groups.

When the five groups were plotted using the fields' coordinates, their distribution showed geographic patterning. This is a useful independent check because location was not used to form the groups. However, a coherent-looking map does not prove that every boundary is correct or that the groups are permanent natural regions. Environmental measures can themselves vary geographically, and the map should be checked against local knowledge and field observations.

![GMM model-selection evidence](figures/gmm_model_selection.png)

## 4. Fields requiring closer inspection

The model gives each field a set of membership probabilities rather than forcing every field into a completely certain assignment. For the current working threshold, a field is placed on the inspection shortlist when its highest zone probability is **below 0.70**.

The notebook reference result identifies **442 fields** below that threshold. These are not automatically errors, and they are not proof that the field lies on a legal or physical boundary. They are the records for which the model has the least confidence about the best-fitting zone.

The threshold is a planning control that should be set with the Ministry's inspection capacity in mind:

- A lower threshold, such as 0.60, would generally produce a shorter inspection list. It would reduce the workload but leave more moderately uncertain fields without a flag.
- A higher threshold, such as 0.80, would generally produce a longer list. It would bring more uncertain cases to officers' attention but require more staff time and travel.

The exact counts at 0.60 and 0.80 have not been calculated in the supplied notebook outputs and should not be guessed. They should be generated from the saved probability results before the Ministry adopts a different threshold.

The Ministry should approve the final threshold after considering inspection budgets, travel time, the consequences of assigning a field to the wrong zone, and the consequences of delaying a decision pending inspection. The technical team can show the likely workload at each setting; the Ministry owns the policy and budget decision.

![Boundary-field evidence](figures/boundary_fields.png)

## 5. The wall map and how to read it

The print wall map should show each surveyed field as a point, colored by its assigned working zone. The legend identifies the five model groups; the axes show longitude and latitude. A separate regional bubble map summarizes each named location: marker position shows its geographic centre, marker size represents the number of surveyed fields, and marker color represents mean standard yield.

**Wall map:** [Open the high-resolution Maji Ndogo zone map](maps/maji_ndogo_wall_map.png)

The wall map is intended as a planning reference and a way to identify patterns that deserve discussion. It should be read alongside the zone profiles and the inspection shortlist, not as a substitute for field visits or official boundary records.

## 6. What this analysis did not determine

This work did not establish legal land boundaries, verify field coordinates on the ground, prove that the five groups are the only or objectively correct agricultural classification, or identify the causes of differences in yield, pollution, or soil conditions. The group profiles are averages and do not describe every field. The inspection list identifies model uncertainty; it does not diagnose the reason for that uncertainty.

The model-selection exercise tested component counts from two to eight. Since the statistical measures did not select five as a clear optimum, the five-zone arrangement should be reviewed if the Ministry's administrative structure changes, if new survey data materially changes the profiles, or if field inspections show that the current grouping is not useful for local decisions.

## Recommended administrative action

1. Review the five zone profiles with regional agricultural officers.
2. Confirm the proposed inspection threshold against available inspection capacity.
3. Use the boundary-field list to plan verification visits, recording the outcome of each visit.
4. Reassess the zone profiles and threshold when new survey data becomes available.

---

*Technical note: The numerical profiles and counts above are the notebook's expected/reference outputs supplied with the project source. Before external client delivery, rerun the notebook against the project dataset and replace any reference values that differ. The image paths are export targets; rendered image assets were not included in the supplied files.*

