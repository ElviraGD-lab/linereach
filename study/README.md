# LineReach study: the test across the 78 municipalities of Asturias (H1)

The files of the registered test of hypothesis H1 (doi:10.17605/OSF.IO/2CF6X, section 8.6). The log of the study is [`docs/OSF-LOG.md`](../docs/OSF-LOG.md). This folder is not part of the plugin package.

| File | What it is |
|---|---|
| `cadastre_78.py` | QGIS script: downloads the 78 cadastre files of buildings and lists them |
| `cadastre_downloads.csv` | the list of those files: release, size and SHA-256 checksum of each |
| `asturias_zone.py` | QGIS script: the 78 municipalities with their area, the boundary of Asturias and the zone of 1 km around it |
| `lines_ideas_tiles.py` | QGIS script: the IDEAS line layer for the whole of Asturias, read tile by tile |
| `buildings_78.py` | QGIS script: the residential buildings of the 78 municipalities in one layer |
| `exposure_78.py` | QGIS script: exposure and length of line by municipality, with the released plugin |
| `run_reports/` | the run reports of the four runs of the algorithm "Distance to power lines": inputs with their checksums |
| `exposure_public.csv` | the table of exposure; a count that rests on 1 to 4 buildings is not shown |
| `exposure_full.sha256` | SHA-256 checksum of the complete table of exposure, which is kept by the author |
| `neighbours.csv` | the pairs of municipalities whose boundaries touch |
| `h1_test.py` | the statistical test: Python 3.12 with NumPy, SciPy and statsmodels, no QGIS |
| `h1_result.txt` | the complete output of the test, started once on 30 December 2026 at 04:47 CET |
| `h1_residuals.py` | exploratory: the same secondary model, fitted with the functions of `h1_test.py`; writes the Pearson residual of every municipality |
| `h1_residuals.csv` | the table it writes: for each municipality the line-related incidents, the incidents the model expects and the residual; not a ranking by risk |
| `residuals_map.py` | QGIS script: the map of those residuals |
| `h1_residuals_map.png` | the map: red, more line-related incidents than the model expects; blue, fewer |

## The table of exposure

One row for each municipality. `dwellings` is D_total(m): the dwellings in all residential buildings of the cadastre file of the municipality. `buildings_X_T` and `dwellings_X_T` are the residential buildings, and the dwellings in them, nearer than T metres (25 or 10) to the nearest line of the line input X: `btn_osm` (BTN and OpenStreetMap together, what the tool uses and what H1 is registered with), `osm`, `btn`, `ideas`. The exposure of the plan is E(m) = `dwellings_btn_osm_25` / `dwellings`. `line_km` is the length of line of BTN and OpenStreetMap together, a stretch that both maps hold counted once; `line_km_per_km2` is L(m).

The public table shows no count that rests on 1 to 4 buildings (`not shown`). The test reads the complete table; the checksum of that table was published here before the exposure was joined to the 112 data (section 12, point 3 of the plan).

## Data

Obra derivada de BTN 2026 CC-BY 4.0 ign.es. © OpenStreetMap contributors, openstreetmap.org/copyright. Origen de los datos: Administración del Principado de Asturias, CC BY 4.0 (Líneas eléctricas, Mapa Topográfico de Asturias 1:5.000, vuelo 2003; Unidades Administrativas, 2026); límites municipales: Instituto Geográfico Nacional (IGN). Derived from Dirección General del Catastro, INSPIRE Buildings, release of 21 August 2026; the cadastre files are not redistributed, and the results are not cadastral information.
