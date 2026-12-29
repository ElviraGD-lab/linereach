# LineReach

Homes within reach of overhead power lines, and how long help takes to reach them.

LineReach is a QGIS tool for QGIS 3.44 and 4.x. For one municipality it finds the residential buildings that stand close to overhead power lines, counts the dwellings in them, and estimates how long a fire engine needs to drive there from the nearest station. It reports the result for three kinds of user: by building, by line section, and by territory.

> Status: in development (December 2026). Version 0.9 is complete (29 December 2026, `CHANGELOG.md`): every check of `CHECKS.md` run and reported, the run on a second municipality with no change to the code among them, and the tests run on GitHub after every push. The next version is in `docs/ROADMAP.md`; there is no release yet.

## Documents

- [`docs/SPEC.md`](docs/SPEC.md): what the tool does, its inputs and outputs, and what it does not do.
- [`docs/ASSUMPTIONS.md`](docs/ASSUMPTIONS.md): every simplification and the direction of its bias.
- [`docs/DATA.md`](docs/DATA.md): data sources, attribution, licences and how each dataset is downloaded.
- [`CHECKS.md`](CHECKS.md): how the result is verified. Written before the first calculation.
- [`docs/OSF-LOG.md`](docs/OSF-LOG.md): the log of the preregistered study: every deviation from the registered plan and every note, with its date and reason.
- [`docs/ROADMAP.md`](docs/ROADMAP.md): the versions on the way to 1.0.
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

## Install

LineReach is a QGIS plugin. There is no release yet, so it is installed from a ZIP file of this repository:

    git archive --format=zip --prefix=linereach/ --output=linereach.zip HEAD

In QGIS: Plugins, Manage and Install Plugins, Install from ZIP. The algorithms appear in the Processing Toolbox, in the group LineReach. The Processing plugin of QGIS must be switched on: the rasters of the grid are written with its GDAL algorithms.

## Data

- [`data/fire_stations_asturias.csv`](data/fire_stations_asturias.csv): the fire stations of Asturias (D6 in `docs/DATA.md`): service, operating hours, point and the source of each row. Points from OpenStreetMap: © OpenStreetMap contributors, ODbL 1.0.

## How it is being built

The tool is built step by step in the open book *From Field to Code: PyQGIS from Scratch*:
https://elviragd-lab.github.io/field-to-code-pyqgis/

## Licence

Code: GNU General Public License, version 2 or (at your option) any later version (`LICENSE`). This is the licence of QGIS itself and the one its plugin repository asks for.

© 2026 Elvira Gayanova
