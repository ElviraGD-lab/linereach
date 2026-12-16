# Checks written before the first calculation

These rules were first written on 19 November 2026, before any data was downloaded or processed, and committed that day to the repository of the book that documents this tool (`field-to-code-pyqgis`, file `CHECKS.md`, commit `995e760`). That commit date is the proof that the rules came before the results. This file continues them. If a rule changes, the change and its reason are recorded below, and results are reported under both versions.

| What we check | How | What counts as a failure |
|---|---|---|
| Distances | A random sample of buildings near the lines and far from them, checked by eye on the PNOA orthophoto | On the orthophoto a building is clearly in a different distance band from the calculated one |
| Totals | Dwellings summed by sub-area against dwellings summed by building | The totals do not match exactly |
| Dwellings | Cadastre dwellings against an independent official count for the same territory | Large discrepancies that we cannot explain |
| Travel time | Several routes worked out by hand, and a comparison with an independent routing engine (openrouteservice) on a random sample of station–building pairs | A time of a different order of magnitude |
| Portability | The same tool run on Cabrales without changing any code | The code has to be changed |
| Robustness | Recalculation with different distance-band boundaries and road speeds | The list of top-priority line sections changes completely |

Whatever a check shows is a result of the project, including a failure.

## Changes to these rules

- **29 November 2026.** Decided in the project review, before the trial run of that evening; the band boundaries in `config/distance_bands.csv` were set after it. Buildings are compared by distance bands measured from the mapped line, not by the distance to the edge of a regulatory strip (see `docs/ASSUMPTIONS.md`, A1 and A3). Reason: the regulatory distance is 5 m for every line up to 220 kV and 6.1 m at 400 kV, a difference smaller than the positional error of the line data. The wording of the checks above does not change: they already speak of distance bands.
- **29 November 2026.** "Dwellings summed by parish" became "by sub-area", and the second source for dwellings is named generically. Reason: parishes exist only in Asturias and Galicia; the tool accepts any polygon layer of sub-areas.
- **4 December 2026.** Travel time: "an independent travel-time formula for fire engines" is replaced by a comparison with an independent routing engine (openrouteservice, HeiGIT) on a random sample of station–building pairs. Reason: we found no travel-time formula for fire engines that has been validated on mountain roads. Limit of the new check: the routing engine also uses OpenStreetMap roads, so it tests our graph, algorithm and speeds, not the road data itself; this is stated wherever the result is reported. At the time of the change, travel times existed only in the trial run of 29 November 2026; the formula had not been applied to them.

## Preregistration

The study built on these checks was preregistered on OSF on 7 December 2026 (date of the DOI record, UTC), before the line, building and road data for the analysis were downloaded: [doi:10.17605/OSF.IO/2CF6X](https://doi.org/10.17605/OSF.IO/2CF6X). The registration holds the research questions, the hypothesis, the analysis plan (version 0.2) and a full statement of what was known about the data beforehand. Any deviation from it is recorded here and in an update to the registration, with its date and reason.
- **15 December 2026.** Clarification of the first sentence of this file. "Before any data was downloaded or processed" is exact for processing: no data had been processed for this tool on 19 November 2026. It is not exact for downloading: a copy of the BTN energy theme had been on the author's disk since 14 September 2026, downloaded for another project, and the IDEAS 1:5000 lines were downloaded on 29 November 2026 for the trial run. Both facts are declared in the registration of the study (section 10) and in its log. The rules themselves do not change.
- **16 December 2026.** Correction of the entry of 15 December 2026. The IDEAS 1:5000 lines were not downloaded on 29 November 2026: the trial run asked the service for the layer, the layer did not load, and the run worked with OSM and BTN only (its log: "ideas valid False", 0 features). The first download of that layer is the one of 14 December 2026. Section 10 of the registration declares the trial run; the copy of BTN of 14 September 2026 is declared in the log of the registration (entry of 13 December 2026), not in section 10. The rules themselves do not change.
