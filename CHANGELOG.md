# Changelog

## Unreleased

### 16 December 2026
- Assumptions: version 0.6. A3 says in its own text that Lena is exploratory in the registered plan and that its figures are not a confirmatory result.
- Data register: version 0.10. D3b corrected: there was no copy of the IDEAS 1:5000 lines before 14 December 2026; the prototype run of 29 November 2026 asked for the layer and did not receive it. Version 0.9 said the opposite by mistake.
- Checks: a dated correction of the entry of 15 December 2026 on the same point.
- Assumptions: version 0.5. A3 now carries the measured agreement of BTN and OpenStreetMap in Lena (calculated on 15 December 2026, inside the 1 km zone, a point every 5 m, tolerances 5 m and 10 m, both directions): 83.0 % and 86.9 % of the BTN length has an OpenStreetMap line that near; 80.2 % and 84.4 % of the OpenStreetMap length has a BTN line that near; 29 km of BTN and 36 km of OpenStreetMap have no line of the other map within 10 m. Lena is the exploratory municipality of the registered plan; the figures are not a confirmatory result.

### 15 December 2026
- Data register: version 0.9. D3b: "before the first download" corrected to "before the download for the tool" (an earlier copy was used in the prototype run of 29 November 2026); the IDEAS services state no date of last update, and the register says so.
- Checks: a dated clarification of the opening sentence (data downloaded before 19 November 2026 for another project and for the trial run).
- Data register: version 0.8. IDEAS 1:5000 power lines (D3b) read from the WFS service on 14 December 2026 by the rectangle of the 1 km zone around Lena: 609 features in the rectangle, 381 inside the zone.

### 14 December 2026
- Data register: version 0.7. Attribution of the IDEAS sources (D1, D3b) rewritten to the wording that the IDEAS terms of use ask for, "Origen de los datos: Administración del Principado de Asturias"; the terms give no formula with a product name, the earlier lines followed one by mistake. The municipal boundaries also name the Instituto Geográfico Nacional, the holder stated in the description of that layer.
- Assumptions: version 0.4. A7 no longer speaks of "vehicles over 3,500 kg": in article 48.1.a of the Reglamento General de Circulación that threshold concerns motorhomes; lorries have the limits of their column whatever their mass. The speeds in `config/road_speeds.csv` do not change.
- Specification, section 9: version 1.0 is accepted after the run on Cabrales; "and one more municipality" is removed, the registered plan of the study names Cabrales only.
- README: status line brought up to date (in development; first sources downloaded).
- Data register: version 0.6. Licence of the IDEAS 1:5000 power lines (D3b) confirmed from the service itself before any download; attribution added; the limit of 1,000 features per request of the service recorded as a condition of reading it.
- Data register: version 0.5. OpenStreetMap (D2): the Geofabrik extract of Asturias downloaded on 14 December 2026, data up to 13 December 2026, 21:20:59 UTC, with its checksums.
- Data register: version 0.4. BTN power lines (D3) downloaded from the CNIG Download Centre on 14 December 2026: theme "Energia", release of 26 June 2026; the attribution now carries the year of the data.
- Specification: the licence of the code reads GPL-2.0-or-later, as decided on 13 December 2026.
- Roadmap: the run on a second municipality leaves version 0.2. Until a version is tagged the tool is developed and tested on Lena only; the run on Cabrales belongs to the checks of version 0.9.

### 13 December 2026
- Licence of the code changed from Apache 2.0 to GPL-2.0-or-later, before any code of the tool is published: the QGIS plugin repository asks for a licence compatible with GPL version 2 or later, and the tool is built on QGIS, which is GPL-2.0-or-later.

### 12 December 2026
- Data register: version 0.3. First download recorded: municipal boundaries (D1) from the IDEAS WFS, 12 December 2026.
- README and citation file: the tool is described as running in QGIS 3.44 and 4.x; the description of the data register matches its content.

### 10 December 2026
- Assumptions: version 0.3. A5 corrected: people can be more or fewer than dwellings; an occupied dwelling usually houses more than one person (INE, 2021 census: 1.78 inhabitants per dwelling).
- Data register: version 0.2. The IDEAS 1:5000 line layer (D3b) added, licence to be confirmed. Data received on request: the tool reads none; where the study's 112 data are kept is stated.

### 8 December 2026
- Study preregistered on OSF before the data download (registration date 7 December 2026, UTC): doi:10.17605/OSF.IO/2CF6X; link added to `CHECKS.md`.

### 6 December 2026
- Road speeds: every value is now the legal limit for vehicles over 3,500 kg (Reglamento General de Circulación, articles 48 and 50) or is marked as our choice; new columns `legal_type` and `source` (`config/road_speeds.csv`). Assumption A7 rewritten.
- Assumptions: version 0.2; the findings of the trial run of 29 November 2026 are no longer quoted (they will be recomputed when the data are downloaded).
- Data register: rewritten as sources, attribution, conditions and downloads (`docs/DATA.md`); licences checked against their official texts. The trial-run findings are no longer quoted.
- Specification: the default sources of the settings files (section 3).

### 4 December 2026
- Platform: the tool runs in QGIS 3.44 and 4.x; it is developed on 4.4 and checked on 3.44 (`docs/SPEC.md`, section 8).
- Specification: the code has two layers, a core in plain Python without QGIS and a QGIS layer (`docs/SPEC.md`, section 8).
- Checks: the travel-time check compares with an independent routing engine instead of a travel-time formula; the reason is recorded in `CHECKS.md`.
- Roadmap: tests and QGIS 3.44 support in 0.2; automatic tests in 0.9.

### 3 December 2026
- Assumptions A1: the regulation is cited from its official text in the BOE; the ministry guide is kept as the explanation.

### 2 December 2026
- Distance bands: the lower boundary belongs to the band and the upper one does not (`from_m <= distance < to_m`).
- Assumptions A3: the BTN positional accuracy is a root mean square error of 3 m (not a standard deviation), maximum 5 m; the IGN specification is now cited.

### 1 December 2026
- Platform: the tool is developed and verified on QGIS 4.4, the first long-term release of the 4 series (released on 20 November 2026).
- Privacy: the number is not shown for cells or sub-areas with fewer than 5 buildings.

### 29 November 2026
- The tool gets its own repository and name, LineReach. Until now it lived only inside the book *From Field to Code: PyQGIS from Scratch*.
- Specification 0.1, assumptions A1–A7, data register.
- Decision: buildings are compared by distance bands from the mapped line, not by the distance to the edge of the ITC-LAT 07 strip (ASSUMPTIONS A1).
- Decision: results by territory accept any polygon layer of sub-areas, not only Asturian parishes.
- Decision: two line sources (OpenStreetMap and BTN) are used together (ASSUMPTIONS A3).
- First trial run of the whole chain on Lena with QGIS 4.2.2; findings in `docs/DATA.md`.
- Roadmap by versions, 0.1 to 1.0.
- `CHECKS.md` carried over from the book repository (rules first committed there on 19 November 2026).
