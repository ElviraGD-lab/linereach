# Changelog

## Unreleased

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
