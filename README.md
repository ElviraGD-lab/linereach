# LineReach

Homes within reach of overhead power lines, and how long help takes to reach them.

LineReach is a QGIS tool for QGIS 3.44 and 4.x. For one municipality it finds the residential buildings that stand close to overhead power lines, counts the dwellings in them, and estimates how long a fire engine needs to drive there from the nearest station. It reports the result for three kinds of user: by building, by line section, and by territory.

> Status: version 1.0.1 (30 December 2026, `CHANGELOG.md`); the first release was 1.0.0, of the same day. Every check of `CHECKS.md` has been run and reported. The code of the calculation and the settings files are those of the tag `v0.4.1`, the version that ran on a second municipality with no change.

## Install

LineReach is a QGIS plugin for QGIS 3.44 and 4.x. It needs nothing besides QGIS. There are two ways to install it:

- From the QGIS plugin repository, when the plugin is listed there: in QGIS, Plugins, Manage and Install Plugins, search for LineReach, Install Plugin.
- From the ZIP file of a release, https://github.com/ElviraGD-lab/linereach/releases: in QGIS, Plugins, Manage and Install Plugins, Install from ZIP.

The two algorithms appear in the Processing Toolbox, in the group LineReach: "All results for one municipality" and "Distance to power lines". The Processing plugin of QGIS must be switched on: the rasters of the grid are written with its GDAL algorithms.

The ZIP file of a release is made from this repository with one command; the file `.gitattributes` names what is left out of it:

    git archive --format=zip --prefix=linereach/ --output=linereach.zip v1.0.1

## What the tool needs

Everything that depends on the place is an input of the algorithm "All results for one municipality". Nothing in the code is true for one municipality only.

| Input | What to give |
|---|---|
| Municipality boundary | a polygon layer with the boundary of the municipality |
| Residential buildings | a polygon layer of residential buildings |
| Field with the number of dwellings | the numeric field of that layer with the dwellings of each building |
| Power line layers | one or more line layers: open maps, the network operator's own data, or both |
| Roads | the layer `lines` of an OpenStreetMap extract (a `.osm.pbf` file of the region) |
| Fire stations | a point layer with the fields `name`, `service` and `hours`; `data/fire_stations_asturias.csv` is the table for Asturias |
| Fire service responsible for the municipality | the name of the service as the field `service` writes it; only its stations are used |
| Sub-areas, and the field with their name | optional: any polygon layer, for example parishes or census sections |
| Projected CRS of the run | a CRS in metres; every layer is reprojected into it (EPSG:25830 for Asturias) |
| Margin for roads and fire stations | metres around the municipality in which roads and stations are taken; 20,000 by default |
| Length of a line section | metres; 500 by default |
| Area and data dates | optional text, written into the run report |
| Folder for the results | a folder that holds none of the result files; the run stops rather than write over a result |

Three settings files in `config/` belong to the tool and can be changed by the user: the distance bands (`distance_bands.csv`), the speed of each road class (`road_speeds.csv`) and the urgency matrix (`urgency_matrix.csv`). Each run records their checksums.

## What the tool writes

One run writes these files to the folder for the results:

| File | What it holds |
|---|---|
| `buildings.gpkg` | every residential building with its dwellings, the distance to the nearest line (`distance_m`), the layer of that line, the distance band, the travel time of a fire engine by day and by night with the station it comes from, and the urgency class |
| `sections.gpkg` | the lines cut into sections, each with the buildings and dwellings near it, the longest travel time among them and the most urgent class |
| `table_by_subarea.csv` | dwellings by sub-area and distance band, with small numbers hidden; written when a layer of sub-areas is given |
| `grid.gpkg`, `grid_urgency.tif`, `grid_dwellings.tif` | the European 1 km grid with the buildings, the dwellings and the most urgent class of each cell; a cell with fewer than 5 residential buildings carries no numbers |
| `completeness.gpkg` | the lines in pieces of 10 m, each with the number of line layers that hold it; written when two or more line layers are given |
| `run_report.txt` | the run report |

The run report is what lets another person repeat the run and get the same result. It records the version of the tool, the time of the run, the versions of QGIS and Python, the note on the area and the dates of the data, the CRS, every input layer with its number of features, its file name and the SHA-256 checksum of the file, the settings with the checksums of the three settings files, and the result in totals.

## What the results do not say

- The distance is measured to the mapped line, that is, to its axis. The outermost conductor hangs nearer to the building, so the distance is overstated by a few metres, most for the highest voltages (`docs/ASSUMPTIONS.md`, A2).
- A mapped line lies a few metres off its real position (A3), and not every mapped line is overhead (A4).
- Open line maps are incomplete. Depending on the map, the number of dwellings nearer than 25 m to a line ranges from 147 to 261 in Cabrales and from 204 to 540 in Lena (`docs/OSF-LOG.md`, note of 29 December 2026 on RQ2). Give the tool every line layer you have, read the completeness map, and name the line layers next to every number.
- Dwellings are not people (A5).
- The travel time is a lower bound: the road at the legal speed limit, with no call handling, no turnout time, no snow and no fallen tree (A6).
- The tool does not say who loses power, does not check compliance with the regulatory distances and does not estimate the probability of a line failure (`docs/SPEC.md`, section 6).

The buildings layer stays with whoever runs the tool. What is published are totals by territory: the table by sub-area and the grid, where a number below 5 residential buildings is not shown (`docs/SPEC.md`, section 7).

## Documents

- [`docs/SPEC.md`](docs/SPEC.md): what the tool does, its inputs and outputs, and what it does not do.
- [`docs/ASSUMPTIONS.md`](docs/ASSUMPTIONS.md): every simplification and the direction of its bias.
- [`docs/DATA.md`](docs/DATA.md): data sources, attribution, licences and how each dataset is downloaded.
- [`CHECKS.md`](CHECKS.md): how the result is verified. Written before the first calculation.
- [`docs/OSF-LOG.md`](docs/OSF-LOG.md): the log of the preregistered study: every deviation from the registered plan and every note, with its date and reason.
- [`docs/ROADMAP.md`](docs/ROADMAP.md): the versions of the tool.
- [`study/`](study/): the test of the registered hypothesis across the 78 municipalities of Asturias: scripts, the table of exposure and its checksum.
- [`CHANGELOG.md`](CHANGELOG.md): what changed and when.

## Code

- [`linereach_core.py`](linereach_core.py): the core, the rules and calculations that need no map. Plain Python with no QGIS imports.
- [`linereach_qgis.py`](linereach_qgis.py): the QGIS layer, the functions that work with QGIS layers and geometry.
- [`linereach_algorithm.py`](linereach_algorithm.py): the Processing algorithm "Distance to power lines" and the LineReach group of the Processing Toolbox.
- [`linereach_results.py`](linereach_results.py): the results, one function for each calculation that works with layers: travel time, urgency class and line sections, table by sub-area, completeness map, grid.
- [`linereach_municipality.py`](linereach_municipality.py): the Processing algorithm "All results for one municipality", which gives all six outputs in one run and writes them to a folder with a run report.
- [`linereach_plugin.py`](linereach_plugin.py): the plugin, which adds the LineReach group when QGIS starts and takes it away when the plugin is switched off.
- [`__init__.py`](__init__.py): makes the folder a Python package and gives QGIS the plugin.
- [`metadata.txt`](metadata.txt): what QGIS reads about the plugin: its name, its version and the versions of QGIS it runs in.
- [`tests/test_core.py`](tests/test_core.py): tests of the core. From this folder, with the Python of QGIS or with any Python 3.12 or later: `python -m unittest discover -s tests -v`.
- [`.github/workflows/tests.yml`](.github/workflows/tests.yml): on GitHub, after every push, the tests of the core on plain Python and the linter.
- [`pyproject.toml`](pyproject.toml): settings of the linter.

## Data

- [`data/fire_stations_asturias.csv`](data/fire_stations_asturias.csv): the fire stations of Asturias (D6 in `docs/DATA.md`): service, operating hours, point and the source of each row. Points from OpenStreetMap: © OpenStreetMap contributors, ODbL 1.0.

## How it was built

The tool was built step by step in the open book *From Field to Code: PyQGIS from Scratch*:
https://elviragd-lab.github.io/field-to-code-pyqgis/

## How to cite

As `CITATION.cff` says. Every release is archived on Zenodo. The DOI of all versions is https://doi.org/10.5281/zenodo.25774276; release 1.0.0 is https://doi.org/10.5281/zenodo.25774277.

## Licence

Code: GNU General Public License, version 2 or (at your option) any later version (`LICENSE`). This is the licence of QGIS itself and the one its plugin repository asks for.

© 2026 Elvira Gayanova
