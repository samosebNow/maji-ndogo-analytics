# Atlas plates

These figures support the Maji Ndogo Agricultural Zone Atlas. They are generated from the supplied farm-survey database using the methods documented in `../README.md`.

| File | Title | What it establishes |
|---|---|---|
| `plate-01-field-map-tsne.png` | t-SNE projection of fields by assigned agricultural zone | Shows local neighbourhood structure after assigning four K-Means zones; not a geographic map. |
| `plate-02-zone-elbow.png` | K-Means inertia across candidate zone counts | Shows the gradual inertia reduction and lack of a sharp elbow. |
| `plate-03-sample-dendrogram.png` | Ward-linkage dendrogram for a 500-field sample | Shows hierarchical merges in the sample, not the full survey. |
| `plate-04-anomaly-overlay.png` | Isolation Forest flags on the t-SNE projection | Shows the mixed spatial pattern of the 283 model flags. |
| `plate-05-zone-profile-heatmap.png` | Relative zone feature profiles | Compares standardized centroid differences across the eight features. |
