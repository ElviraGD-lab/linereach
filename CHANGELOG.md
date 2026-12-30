# Changelog

## 1.0.1, 30 December 2026

The version for the QGIS plugin repository. One change to the plugin against 1.0.0: the e-mail address of the author in `metadata.txt`. The upload form of the repository asks the author to confirm that this address is kept current and that letters to it are answered; the address in 1.0.0 was a GitHub address that receives no mail. The code of the calculation and the settings files are those of the tag `v0.4.1`.

### 30 December 2026
- Release 1.0.0 published on GitHub (tag `v1.0.0`) and archived by Zenodo: https://doi.org/10.5281/zenodo.25774277. The DOI of all versions: https://doi.org/10.5281/zenodo.25774276.
- `metadata.txt`: an e-mail address of the author that is read; version 1.0.1.
- `README.md`: how to cite, with the DOI. `CITATION.cff`: the version.
- OSF log: a note on the releases.
- Release 1.0.1 published on GitHub (tag `v1.0.1`) and archived by Zenodo: https://doi.org/10.5281/zenodo.25774338. Its package differs from the package of 1.0.0 in `metadata.txt` and in five documents (`README.md`, `CHANGELOG.md`, `CITATION.cff`, `docs/ROADMAP.md`, `docs/OSF-LOG.md`); it installs in QGIS 4.4.0 and in QGIS 3.44.16 and shows version 1.0.1 and the two algorithms.
- The package of 1.0.1 uploaded to the QGIS plugin repository: https://plugins.qgis.org/plugins/linereach/. The scan of the repository: 5 checks of 5 passed, no issue found. The plugin is listed there after the e-mail address of the author is confirmed and a reviewer of the repository approves the version.
- The Qt6 check of the repository, which is informational and blocks nothing, names one place: `QgsVectorLayerDirector.DirectionBoth` in `linereach_results.py`, an enum value written without the name of its enum. QGIS 4.4.0 accepts the short name, and the plugin runs there as it is (see 1.0.0). The full name, `QgsVectorLayerDirector.Direction.DirectionBoth`, is the same value in QGIS 3.44.16 and in QGIS 4.4.0. It goes into the first version after the study (`docs/ROADMAP.md`): until the study is complete the code of the calculation stays as tagged.
- OSF log: the registration of the study updated on OSF on 30 December 2026, before the exposure of the 78 municipalities is computed (`docs/OSF-LOG.md`).
- Study, hypothesis H1 (`study/`): the exposure of the 78 municipalities of Asturias computed with the released plugin (244,663 residential buildings with 658,333 dwellings; 12,395 dwellings, 1.88 %, nearer than 25 m to a line of BTN or OpenStreetMap; 6,079.9 km of line on 10,612.9 km2). The scripts, the public table of exposure, the checksum of the complete table and the script of the statistical test are published before the exposure is joined to the 112 data. `.gitattributes`: the folder `study` is left out of the plugin package.
- OSF log: a correction to the note on the exposure: where the 45 pairs of buildings with a shared identifier lie, and how many residential buildings lie outside the boundary polygon of the municipality of their cadastre file (490 of 244,663; assumption A8). No figure of the table of exposure changes.
- Study, hypothesis H1: the registered test, started once on 30 December 2026 at 04:47 CET, after the table of exposure and the script were published. Its complete output: `study/h1_result.txt`. Spearman rho = 0.096, one-sided p = 0.2004, N = 78: H1 is not supported, which is not evidence of no association. The correlation of exposure with road incidents (0.173) is not smaller, so the association cannot be distinguished from general storm and forest exposure. All figures: `docs/OSF-LOG.md`.
- Study, exploratory analyses of the plan, after the result of H1: the residuals of the secondary model and their map (`study/h1_residuals.py`, `study/residuals_map.py`, `study/h1_residuals_map.png`; Moran's I 0.236: municipalities with more incidents than expected lie together along the western and central coast), and the dwellings of the cadastre against the INE 2021 census for the 78 municipalities (658,333 against 674,342, -2.4 %; by municipality from -11.3 % to +20.8 %). The analysis with the share of forest was not carried out. Details and limitations: `docs/OSF-LOG.md`.
- Study: the table of residuals of the secondary model by municipality published, `study/h1_residuals.csv`.

## 1.0.0, 30 December 2026

The first release. The calculation is that of version 0.9: the code of the calculation and the settings files are those of the tag `v0.4.1`. New are the text for users in `README.md`, the package of the plugin and its metadata. From this version the number has three parts, as the QGIS plugin repository asks.

### 30 December 2026
- Text for users in `README.md`: how to install the plugin, what the tool needs, what it writes, what the run report records, and what the results do not say.
- `metadata.txt`: version 1.0.0; the home page of the plugin, tags, a changelog entry and the flags `experimental` and `deprecated`; the description says that the plugin has no dependencies besides QGIS.
- `.gitattributes`: `git archive` leaves out of the plugin package what a user of QGIS does not need: the tests, the settings of the linter, the GitHub workflows, the local hook and the Git settings files. The package holds 23 files.
- `CITATION.cff`: version and date of the release.
- Checked on the package: it installs from the ZIP file into an empty profile of QGIS 4.4.0 and of QGIS 3.44.16 and shows version 1.0.0 and the two algorithms. In both, the run on Lena gives the run report of version 0.4.1 except for the lines of the tool version, the time of the run and the version of QGIS, and for each of the 4,183 residential buildings the same distance, band, line layer, travel times, urgency class and line section.
- The code of the package read with flake8 7.5.0, bandit 1.9.4 and detect-secrets 1.5.0, the kinds of tools the scan of the QGIS plugin repository uses: no error, no security finding, no secret. Four functions are above the complexity limit of 10 that the scan reports as a warning (`read_bands`, `read_urgency`, `travel_times`, `Municipality.processAlgorithm`); the code of the calculation stays as tagged.

## 0.9, 29 December 2026

The fifth version. It is not a release. The six checks of `CHECKS.md` have been run and reported: totals (the dwellings by sub-area equal the dwellings by building: Lena 8,196, Cabrales 3,260), dwellings against the census (passed), travel time (not failed), robustness (passed), portability (the run on Cabrales with no change to the code: passed), and distances, which did not reach its threshold (70 of 100 buildings confirmed against 90) because the line maps do not hold every line seen on the orthophoto, not because of the calculation. The tests run on GitHub after every push. The code of the calculation and the settings files are those of the tag `v0.4.1`: version 0.9 changes the version number and the documents only.

### 29 December 2026
- Tests on every push: `.github/workflows/tests.yml` runs the 16 tests of the core on GitHub with plain Python 3.12, without QGIS, and then the linter ruff 0.17.8. Settings of the linter in `pyproject.toml`: the rule on the order of imports (I001) is switched off, the tool keeps its own order.
- Three remarks of the linter fixed: two lines of the run report written in several pieces now stand in parentheses (ISC004), and one name that is not used is `_tree` (RUF059). The calculation does not change: for Lena the run report is the same.
- OSF log: two decisions fixed before the tagged version (the tables of RQ1 are computed inside the boundary of the municipality; the statistics of H1 are computed outside QGIS, in Python 3.12 with SciPy and statsmodels) and a note: two announced exploratory analyses that need forest cover are not carried out.
- Check "Robustness": how the recalculation is done is fixed before it (`CHECKS.md`, 29 December 2026; four factors in `config/checks.csv`).
- Version 0.4.1, tag `v0.4.1`: the version with which development on Lena ends. From this tag to version 1.0 the code of the calculation and the settings files do not change.
- Algorithm "All results for one municipality": at the start of the run it checks that the algorithm `gdal:rasterize` is there, and stops with a message that says what to switch on. Until now a run with the Processing plugin switched off stopped at the first raster, after three layers were written. The calculation does not change: for Lena the run report is the same.
- Check "Dwellings" (Lena): 8,196 dwellings in the residential buildings of the cadastre (release of 21 August 2026) against 8,156 in the census of INE (1 January 2021), +0.5 %; threshold 10 %: passed.
- Check "Travel time" with this version, on the 30 pairs drawn on 26 December 2026 and the times received from openrouteservice that day: 29 pairs with a route; ratio of the tool's time to that of openrouteservice from 0.528 to 1.011, median 0.715; none outside 1/10 to 10: not failed.
- Check "Distances" by the voltage class of the nearest BTN line, as the rule of 23 December 2026 asks (buildings, confirmed against BTN, confirmed against the tool): below 100 kV 76, 59, 62; 100 to 150 kV 2, 1, 1; 220 kV 3, 3, 3; 400 kV 19, 7, 8. Two classes hold too few buildings to say anything; near the 400 kV lines 7 of 19 are confirmed.
- Check "Robustness" (Lena), by the rule fixed before the recalculation: of the 20 top-priority line sections, 16 stay among the first 20 with the band boundaries times 0.8, 16 with the boundaries times 1.2, 12 with the road speeds times 0.8 and 16 with the speeds times 1.2. Smallest count 12, threshold 10: passed.
- Documents: data register, INE census (D7) with its licence, attribution and download, the terms of openrouteservice (D8) as read on 26 December 2026; specification, section 5: the table by sub-area is a CSV file, the grid is a GeoPackage layer and two GeoTIFF rasters; sources D9 and D10 are marked as not used.
- Check "Portability": version 0.4.1 ran on Cabrales (INE 33008) with no change to the code or to the settings files, and wrote all its outputs: passed. Cabrales: 3,025 residential buildings with 3,260 dwellings; by distance band 59, 153, 426, 953 and 1,434 buildings; a travel time for every building; urgency classes 1 to 5: 110, 242, 509, 643 and 1,521 buildings; 494 line sections, 79 with buildings near them; grid: 53 cells, 35 shown; table by parish: 50 rows, 19 hidden.
- Study: the agreement of the three line maps (RQ1) and the dwellings near lines by line map (RQ2), for Lena and Cabrales, with the exploratory tables announced for them; the figures are in the OSF log (`docs/OSF-LOG.md`, 29 December 2026).
- Data register: the downloads for Cabrales (boundary and parishes, IDEAS lines, cadastre buildings).
- Position error of the lines (RQ3 of the study): the seed, 20261229, and the rule of the simulation are fixed before it is made: 1,000 realisations; every line feature shifted as a whole by a random vector, normal with a standard deviation of 2.12 m on each axis and never longer than 5 m (the stated accuracy of BTN); line inputs BTN alone, and BTN and OpenStreetMap together; in each realisation the dwellings nearer than 25 m to a line; reported as the median and the 2.5th and 97.5th percentiles.
- Position error of the lines (RQ3), 1,000 realisations with seed 20261229: dwellings nearer than 25 m with the lines as mapped, then the median and the 2.5th and 97.5th percentiles of the 1,000 counts. Lena: BTN alone 272, then 274 and 266 to 292; BTN and OpenStreetMap together 397, then 404 and 393 to 423. Cabrales: BTN alone 147, then 145 and 137 to 152; BTN and OpenStreetMap together 261, then 260 and 245 to 272. The error of position moves the count by a few per cent, far less than the choice of the map does.

## 0.4, 29 December 2026

The fourth version. It is not a release. The tool is a QGIS plugin, installed from a ZIP file in QGIS 3.44 and 4.x. One algorithm, "All results for one municipality", gives all six outputs of the specification in one run: the buildings with distance, band, travel time and urgency class; the line sections; the table by sub-area; the grid of zones with no individual buildings, as a layer and as two rasters; the completeness map of the line data; the run report. Lines that OpenStreetMap tags as conductors inside substations (`line=busbar`, `line=bay`) are left out and counted in the run report. The version of the tool is written in one place, `metadata.txt`. For Lena the run gives the same numbers as the separate calculations before it, in both versions of QGIS.

### 29 December 2026
- Results module `linereach_results.py`: the calculations that work with layers, one function for each: travel time, urgency class and line sections, table by sub-area, completeness map, grid and its rasters. A function takes layers and settings and gives back layers and numbers. Nothing in it belongs to one place: buildings are told apart by their feature id, and the field with the number of dwellings and the field with the names of the sub-areas are inputs.
- Algorithm "All results for one municipality" (`linereach:municipality`, `linereach_municipality.py`), 14 inputs: it checks the input, calls "Distance to power lines" and the functions of the results module, and writes the results to a folder as new files, with a run report; it stops if the folder already holds a file with one of their names. It runs in the main thread (`NoThreading`). In the run report the numbers of a class with fewer than 5 buildings are not written.
- Conductors inside substations: OpenStreetMap ways tagged `line=busbar` or `line=bay` are left out by both algorithms and counted in the run report (assumption A4; OSF log, deviation of 16 December 2026). Lena: none among the 132 OpenStreetMap lines, so no number of Lena changes.
- Run report: the file of a layer is found with `QgsProviderRegistry.decodeUri`, so a layer read from a CSV file or from an OpenStreetMap extract is reported with its file and checksum; a layer whose provider does not count its features is reported as "features not counted".
- Lena in one run of the plugin, QGIS 4.4.0 and 3.44.16: 4,183 buildings, by band 53, 175, 395, 950 and 2,610; a travel time for every building; classes 1 and 2 not shown, class 3: 184 buildings and 284 dwellings, class 4: 504 and 584, class 5: 3,456 and 7,287; 1,011 line sections, 219 with buildings near them; grid: 97 cells, 79 shown; table by sub-area: 125 rows, 55 hidden; completeness with the two line layers the tool reads: BTN 175.1 km on both maps and 27.4 km only on BTN, OpenStreetMap 176.4 km and 28.8 km. Compared with the earlier calculations building by building: distance within 0.005 m; band, travel time, class and section equal for all 4,183 buildings; sections, grid and table equal. The two versions of QGIS give the same report except its time and the version of QGIS.
- Known limit: the rasters of the grid are written with `gdal:rasterize`, an algorithm of the Processing plugin of QGIS. With that plugin switched off the run stops at the first raster, after three layers are written. A check at the start of the run is to be added.

### 28 December 2026
- Core: `grid_cell` gives the lower-left corner of the grid cell that holds a point (cells counted from the origin of the CRS; a cell includes its left and lower edges), `cell_code` writes the code of a 1 km cell of the European grid as INSPIRE writes it (`1kmN2599E4695`, the example of D2.8.I.2, section 5.2.1, is a test). Tests: 16.
- Grid for Lena (output 4; exploratory in the study, section 13, item 2): every residential building is counted in the cell of the European 1 km grid, Grid_ETRS89-LAEA (EPSG:3035), that holds its point on surface; a cell gets its buildings, its dwellings and its most urgent class, and a cell with fewer than 5 residential buildings carries no numbers. Lena: residential buildings in 97 cells; 79 cells shown, with 4,142 of 4,183 buildings and 8,152 of 8,196 dwellings; 18 cells with no numbers (41 buildings, 44 dwellings together). Most urgent class of the shown cells: class 1 in 1 cell, class 2 in 15, class 3 in 24, class 4 in 15, class 5 in 24. Saved as a layer of squares and two rasters of 17 x 23 pixels of 1000 m, one pixel for one cell (urgency class; dwellings). Checked: the buildings of the cells add up to the buildings of the layer; the rasters have 79 pixels with data and the dwellings raster sums to 8,152; the buildings of the largest cell (504) counted again by geometry. The calculation is in the scripts of the book `field-to-code-pyqgis`; the rule of the cell is in the core.
- Documents: the grid is step 7 of the calculation (specification, section 4); assumption A9, the grid is one of many possible grids.
- Plugin: the folder of the tool is a QGIS plugin. `metadata.txt` (QGIS 3.44 to 4.99, with a Processing provider), `__init__.py` with `classFactory`, and `linereach_plugin.py`, which adds the LineReach group when QGIS starts and takes it away when the plugin is switched off. Inside the package the algorithm imports the core and the QGIS layer with relative imports. Installed from a ZIP file made with `git archive`, in QGIS 4.4.0 and in QGIS 3.44.16: for Lena the two versions give the same distance, band and line source for all 4,183 residential buildings, and the totals by band are the ones recorded before the packaging, 53, 175, 395, 950 and 2,610.
- The version of the tool is written in one place, `metadata.txt`, and the algorithm reads it from there for the run report. Until 0.4 is complete it is `0.4.dev0`. Until now the algorithm still wrote 0.2 in the run report, although 0.3 was complete.
- Distance check of 23 December 2026, clarification: the 3 buildings counted as "from all three" are the possible gaps by the rule (the measured line in a nearer band than the nearest line of all three maps). For each of them a map holds a line 1.4 to 7.7 m farther than the measured one, within the accuracy of the maps and of the measurement, so the check shows no line that is clearly absent from all three maps. The maps stay incomplete: the line is missing from at least one map for 47 of 100 buildings by the rule, for 44 when a map line up to 10 m farther still counts. OSF log: a note.

## 0.3, 27 December 2026

The third version. It is not a release. Travel time from the nearest fire station of the responsible service for every residential building, by day and by night; the urgency class of every building from the urgency matrix, a settings file whose values are our choice; the lines cut into sections, each with the buildings and dwellings near it, the longest travel time among them and the most urgent class. Outputs 1 and 2 of the specification are complete. The calculation of travel time, urgency and sections is in the scripts of the book `field-to-code-pyqgis`; the rules are in the core, with tests.

### 27 December 2026
- Road speeds: the class `pedestrian` at 10 km/h, a value of our choice (`config/road_speeds.csv`, 17 classes; assumption A7). With it the 9 buildings of La Pola without a road got a time, 8.1 to 8.3 min, but 7 other buildings lost theirs: their nearest node now lay on a pedestrian street cut off from the network.
- Travel time: a building is joined in a straight line to the nearest node of the road graph that a station reaches (assumption A6). Lena: 4,183 of 4,183 residential buildings with a time, median 12.0 min, longest 27.6 min; against the times of 26 December 66 buildings changed, by -0.35 to +0.41 min; 21 buildings lie more than 100 m from their node, the farthest 351 m, and for them the time is understated most.
- Core: `read_urgency` reads and checks `config/urgency_matrix.csv` (distance band x travel-time band -> class 1, first, to 5; a time band includes its lower boundary only; the last one has no upper boundary), `urgency_class` gives the class of a building from its band and its minutes; a building with no time is placed in the slowest time band. The matrix was written before the classes of Lena were computed and was not changed afterwards. Tests: 14.
- Urgency classes for Lena, from the night time: classes 1 and 2 together 39 buildings with 41 dwellings (shown together: one of them has fewer than 5 buildings), class 3: 184 buildings and 284 dwellings, class 4: 504 and 584, class 5: 3,456 and 7,287. Checked: class 3 counted directly from bands and minutes, 184.
- Line sections for Lena: the lines of BTN and OpenStreetMap cut into sections of at most 500 m (our choice): 1,011 sections, 221.8 km of BTN and 231.0 km of OpenStreetMap; every building nearer than 100 m to a line (1,573 buildings, 2,310 dwellings) is joined to its nearest section; 219 sections have such buildings, 23 of them in classes 1 and 2 together (9.8 km), 59 in class 3, 68 in class 4, 69 in class 5. Checked: the distance to the nearest section equals the stored distance to the nearest line for all 1,573 buildings (largest difference 0.005 m); the dwellings of the sections add up to 2,310. One real line is often on both maps, so there are more sections than real pieces of line; a building is counted once. No list or map of sections by class is published.
- Documents: A5 says that 1.78 inhabitants per dwelling counts all dwellings; the cadastre feed is organised by territorial office, not by province (data register, D4); the rule on hidden cells says what it protects against, subtraction from the total of a row or a column (specification, section 7).

### 26 December 2026 (night)
- Travel time for every residential building: roads and stations within a zone around the municipality, the graph, and each building joined in a straight line to the nearest node of the graph. Lena: 4,174 of 4,183 buildings with a time, median about 12 min, longest 27.6 min, nearest station Mieres for all; 9 buildings (32 dwellings, all in the parish of La Pola) are joined to a piece of street 8.7 m long whose only links are pedestrian streets, a class with no speed in `config/road_speeds.csv`, so no road from a station reaches them; they are listed one by one. Recalculated with a 30 km zone (7 stations by day): no time changes, so 20 km is enough for Lena. Check "Travel time" (`CHECKS.md`, 26 December 2026): 30 pairs, 29 routes from openrouteservice, ratios 0.528 to 1.011, median 0.715; not failed.

### 26 December 2026
- Core: road speeds are read from `config/road_speeds.csv` by `read_speeds`, which checks every line (the columns, an empty or repeated class, a speed that is not a number above 0, an empty source); the dictionary of speeds in the core is removed, so the settings file is the only place of the speeds (assumption A7). `road_speed` gives the speed of one road segment: the speed of its class, or its OpenStreetMap `maxspeed` if that is a whole number of km/h and lower. Two tests (12 tests).
- `data/fire_stations_asturias.csv` (D6): the 19 stations of SEPA and the stations of Oviedo and Gijón, with service, operating hours, point and the source of each row. Checked: every point agrees with the OpenStreetMap object of its row; the point of Gijón lies 40 m from the coordinates published by the city. For Lena, 3 stations of SEPA lie within 20 km of the boundary (Mieres 5.0 km, Proaza 13.3 km, San Martín del Rey Aurelio 16.2 km); the station of Oviedo, 18.7 km, belongs to another service and is not used.
- Roads for Lena: 22,197 segments of OpenStreetMap inside the 20 km zone, 5,574.3 km, each with its speed and minutes; 1,592 segments are slower than their class because of `maxspeed`; the `oneway` tag is kept for routing. Checked: the length summed by class equals the total; the minutes of the longest segment (secondary, 15,377 m, 80 km/h) recomputed by hand: 11.53.
- Travel time for Lena: a graph of the roads (294,341 nodes, 579,160 edges; direction from `oneway`, cost in seconds from `speed_kmh`), the stations tied to the nearest road, Dijkstra from each station and the smallest time at every node, by day (all stations) and by night (stations staffed 24 h). Lena: the nearest station for all 36,413 nodes inside the municipality is Mieres; median 17.2 min, longest 42.9 min; by night the same (the three stations are staffed 24 h); 5,516 nodes of the zone are not connected to the stations. Checked: the longest route recounted from the roads layer, 42.85 min against 42.90 min from the graph. Not yet in the algorithm: it joins the buildings to the roads first.

## 0.2, 25 December 2026

The second version. It is not a release: the first release, with a DOI, is planned for 1.0. The core in plain Python with tests; the calculation of distance and band as one Processing algorithm, "Distance to power lines", with any number of line layers (the open maps, the network operator's data or both), settings in files and a run report (output 6). The same module runs unchanged in QGIS 3.44.16 and 4.4.0; checked on Lena: on all 4183 residential buildings the distance, the band and the line source are identical in both, and the two run reports differ only in the time of the run and the version of QGIS.

### 25 December 2026 (late)
- `TOOL_VERSION` is "0.2". Run in QGIS 3.44.16 (Qt 5) and 4.4.0 (Qt 6) on Lena with the same input files: identical results for every building.

### 25 December 2026 (evening)
- Run report (output 6): every run of "Distance to power lines" writes a text file with the tool version (`0.2.dev0`, as PEP 440 writes the work towards 0.2), the full id of the algorithm, the time of the run with its time zone, the versions of QGIS and Python, the user's note on the area and the dates of the data, the CRS of the run, every input layer with its number of features, file name and SHA-256 of the file, the bands file with its SHA-256, and the result by band. Only file names are written, not paths. New parameters: NOTE (optional text) and REPORT (output text file). Checked on Lena: the SHA-256 sums agree with `shasum -a 256`; a second run on the same files differs only in the time of the run.

### 25 December 2026
- The Processing algorithm "Distance to power lines", `linereach_algorithm.py`, with the LineReach group of the Processing Toolbox. Parameters: the residential buildings, one or more power line layers (the open maps, the network operator's own data, or both) and the projected CRS of the run. For every building it gives the distance in metres to the nearest line of any of the layers, the name of that layer and the distance band from `config/distance_bands.csv` (output 1, without travel time). Progress, cancel and a summary in the log; a clear error for a CRS in degrees or no line layer. Checked on Lena: on all 4183 residential buildings the same distances (within the centimetre rounding of the distance script) and the same bands as the scripts of version 0.1.

### 24 December 2026
- The QGIS layer gets its own module, `linereach_qgis.py`: `find_by_code` (one feature of a layer by its code) and `nearest_line` (distance to the nearest line and its id), moved from the lesson scripts without changes. Checked on Lena: on all 4183 residential buildings the distance agrees with the field written by the distance script within its rounding to the centimetre.
- Core: `class_of_tag`, the BTN voltage class of an OpenStreetMap voltage tag, moved into the core from the distance script; a test for it (10 tests). Checked on Lena: the same class for all 1939 buildings whose nearest line is from OpenStreetMap.

### 23 December 2026
- The core in plain Python, with no QGIS imports, is published as `linereach_core.py`: distance bands, voltage parsing and classes, the regulatory strip (for reference only, assumption A1), hidden cells of a table, minutes on a road segment. Version 0.2 begins.
- First tests of the core, `tests/test_core.py` (Python `unittest`, 9 tests): the bands file, band boundaries, a negative distance, counts by band, two circuits on one line, a voltage tag that is not a number, voltage classes, hidden cells in a two-by-two table, minutes on a segment.

## 0.1, 23 December 2026

The first version. It is not a release: the first release, with a DOI, is planned for 1.0. For one municipality (Lena, the exploratory municipality of the study) it gives the distance from every residential building to the nearest line of BTN and OpenStreetMap, the distance band, the table by sub-area with small cells hidden, and the completeness map of the line data: outputs 1 (without travel time), 3 and 5 of the specification. The code is the scripts of chapters 5 and 6 of the book `field-to-code-pyqgis`, published with its lessons. The distance check reproduced the calculation and failed by the preregistered threshold because the open line maps are incomplete (`docs/OSF-LOG.md`, 23 December 2026).

### 23 December 2026
- Completeness map of the line data (output 5): the lines of BTN, OpenStreetMap and IDEAS cut into pieces of 10 m; each piece inside the municipality is marked with the number of maps that hold a line within 10 m of its middle. In Lena, only on one map: BTN 10.5 km (5.2 %), OpenStreetMap 18.0 km (8.8 %), IDEAS 47.1 km (20.8 %). A line that is on none of the maps cannot appear on it.
- Distance check, Lena (exploratory): the calculation reproduced; 70 of 100 buildings confirmed against BTN (threshold 90), 74 of 100 against the band computed by the tool. The open line maps are incomplete: the line seen on the orthophoto is missing from at least one map for 47 of 100 buildings, from all three for 3. OSF log: a note with the result.
- Specification: version 0.8. Power lines: the user can give the network operator's own line data instead of the open maps or with them.
- Checks: a dated entry on how the distance check was carried out: five fixed outcomes per building; blind; only lines on metal pylons recorded, lines on wooden poles inside villages and towns not.
- OSF log: a deviation (section 9) and a note with the observations made during the check, to be verified.
- Data register: version 0.15. D5: the orthophoto also saved locally around the buildings of the sample.
- Checks: how measured and computed distances are compared, fixed before they are joined: main comparison with BTN, second with all three maps; an OSF log decision on the same.
- Checks: a dated correction: the second comparison uses the band computed by the tool from BTN and OpenStreetMap, not from three maps.
- Checks: the measured distances are also compared with each line map on its own, as a description; OSF log: the observations of the check in the words of the person who made it.

### 22 December 2026
- Checks: the seed of the distance sample (20261222) added to `config/checks.csv`; a dated entry in `CHECKS.md` fixes, before the draw, how the sample is drawn and how each building is judged on the orthophoto.
- Data register: version 0.14. D5, the PNOA orthophoto, recorded as used: viewed through the IGN map service on 22 December 2026, not downloaded; at the centre of Lena, flight of 2023-09, 0.25 m.
- OSF log: a decision entry on the same rule (section 9 of the plan).

### 20 December 2026
- Specification: version 0.7. Section 7: if a table is published together with its totals, more cells are hidden, so that no hidden number can be found by subtraction.
- OSF log: a note on this rule (section 15 of the plan).

### 17 December 2026
- OSF log: the log of the preregistered study is published as `docs/OSF-LOG.md` (entries from 13 December 2026); README and CHECKS link to it.
- Checks: a dated correction of the entry of 16 December 2026 on what was processed before the sample sizes were fixed.

### 16 December 2026
- Specification: version 0.6, one number for the whole file instead of a list of updated sections. Section 4: the projected CRS is the one in which the region publishes its official data, a setting of the run (EPSG:25830 for Asturias); "EPSG:25830 for peninsular Spain" was wrong, mainland Spain spans UTM zones 29, 30 and 31. The voltage class of the nearest line is recorded with the distance, and the distance is stated to be measured to the axis of the line. Section 3: fire stations of the responsible service only; sample sizes of the checks as a settings file. Section 7: the threshold of 5 is counted in residential buildings, and what is hidden is the number of dwellings.
- Assumptions: version 0.7. A2: the effect for 220 and 400 kV lines is named and results are reported by voltage class. A3: the BTN accuracy is stated for clearly identifiable points, as the specification measures it; lines under forest may be less accurate and may have gaps; the maps differ in date and are not independent; the check of the two sources is described as done, and its repetition by voltage class with an edge margin is added. A4: substation conductors (`line=busbar`, `line=bay`) excluded; the maps differ in the part of the network they hold. A6: stations of the responsible service only, the 20 km margin checked with 30 km, unreached buildings listed. A7: `maxspeed` lower than the class limit is used; the understatement is uneven and compresses the difference between near and remote buildings.
- Data register: version 0.11. Two tables: sources the tool reads, and sources of the study and its checks (IDEAS 1:5000 lines and the PNOA orthophoto move to the second). D2: roads come from the same extract as the lines. D4: the feed is organised by province, each file holds one municipality. D6: the table of fire stations names its sources. New study sources: INE 2021 census dwellings (D7), openrouteservice (D8), CartoCiudad (D9), Mapa Forestal de España (D10). D3b: WFS paging for larger areas.
- Checks: sample sizes and failure thresholds fixed in `config/checks.csv`, before any building was downloaded; the entries of 15 and 16 December moved under "Changes to these rules", where they belong.
- Roadmap: travel time (now 0.3) comes before the grid of zones (now 0.4); the run on all 78 municipalities is part of 1.0.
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
