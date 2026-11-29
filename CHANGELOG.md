# Changelog

## Unreleased

### 29 November 2026
- The tool gets its own repository and name, LineReach. Until now it lived only inside the book *From Field to Code: PyQGIS from Scratch*.
- Specification 0.1, assumptions A1–A7, data register.
- Decision: buildings are compared by distance bands from the mapped line, not by the distance to the edge of the ITC-LAT 07 strip (ASSUMPTIONS A1).
- Decision: results by territory accept any polygon layer of sub-areas, not only Asturian parishes.
- Decision: two line sources (OpenStreetMap and BTN) are used together (ASSUMPTIONS A3).
- First trial run of the whole chain on Lena with QGIS 4.2.2; findings in `docs/DATA.md`.
- Roadmap by versions, 0.1 to 1.0.
- `CHECKS.md` carried over from the book repository (rules first committed there on 19 November 2026).
