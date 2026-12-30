# Roadmap

The tool grows in versions. Each version leaves a result that can be shown and checked. There are no promised dates: a version is released when its checks are done.

| Version | What the tool can do | Outputs of the specification |
|---|---|---|
| 0.1 | Distance from every residential building to the nearest line of two sources, distance bands, table by sub-area, completeness map of the line data | 1 (without travel time), 3, 5 |
| 0.2 | Core in plain Python with tests; the same calculation as one Processing algorithm, with settings in files and a run report; runs in QGIS 3.44 and 4.x | + 6 |
| 0.3 | Travel time from fire stations, urgency class, line sections | 1 and 2 complete |
| 0.4 | Grid of zones with no individual buildings; the tool is a QGIS plugin installed from a ZIP file; one algorithm gives all the outputs for one municipality in one run | + 4; all six in one run |
| 0.9 | Every check in `CHECKS.md` run and reported, the run on Cabrales without any change to the code among them; tests run automatically on every commit | |
| 1.0 | The first release: text for users, the plugin package for the QGIS plugin repository, DOI | all six |

Done: 0.1, 23 December 2026; 0.2, 25 December 2026; 0.3, 27 December 2026; 0.4, 29 December 2026; 0.9, 29 December 2026; 1.0.0 and 1.0.1, 30 December 2026 (`CHANGELOG.md`). From 1.0.0 the version number has three parts, as the QGIS plugin repository asks.

With 1.0: a run on all 78 municipalities of Asturias, for the test of the preregistered hypothesis against the 112 calls about trees on lines.

After the study: the enum value `QgsVectorLayerDirector.DirectionBoth` written with the name of its enum, as the Qt6 check of the QGIS plugin repository asks (`CHANGELOG.md`, 1.0.1). Until the study is complete the code of the calculation and the settings files stay those of the tag `v0.4.1`.
