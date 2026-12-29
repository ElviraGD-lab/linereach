# LineReach: specification

Version 0.11, 29 December 2026 (version 0.1: 29 November 2026). What changed in each version is recorded in `CHANGELOG.md`. This is the single statement of what the tool does. If the book, the code and this file disagree, this file is corrected first and the others follow.

## 1. The question

For one municipality: **which residential buildings stand close to overhead power lines, and how long does help take to reach them?**

The tool measures consequences, not probability. It says where a line failure would touch homes and how far those homes are from a fire station. It does not say how likely a failure is.

## 2. Users and what each one needs

| User | Decision | Level of the result |
|---|---|---|
| Distribution company | Which line sections to patrol and clear first | Line sections |
| Fire service and 112 | Which homes near lines are far from help | Buildings |
| Municipality | Where in the territory homes are both near lines and far from help | Sub-areas and a grid |

## 3. Inputs

Everything that depends on the place is an input. Nothing in the code is true only for one municipality.

| Input | Form | Default source in Spain |
|---|---|---|
| Municipality boundary | polygon layer | regional or national boundary service |
| Power lines | one or more line layers, with an optional voltage field; the open maps are incomplete (distance check of 23 December 2026, `CHECKS.md`), so the user can give the network operator's own line data instead of them or with them | OpenStreetMap and BTN (IGN) |
| Residential buildings | polygon layer with a dwellings field | Cadastre INSPIRE Buildings |
| Roads | line layer with a road class field | OpenStreetMap regional extract |
| Fire stations | point layer or CSV with operating hours and the responsible service | the user's table; only stations of the service responsible for the municipality are used, even if a station of a neighbouring region is nearer by road |
| Sub-areas (optional) | any polygon layer: parishes, census sections, districts | the user's layer |
| Road speeds | `config/road_speeds.csv` | settings file, each value with its source |
| Distance bands | `config/distance_bands.csv` | settings file |
| Urgency matrix | `config/urgency_matrix.csv` | settings file; time bands and classes are our choice |
| Sample sizes and thresholds of the checks | `config/checks.csv` | settings file, each value with its reason |

Buildings and lines are taken inside the municipality (lines also 1 km around it). Roads and fire stations are taken with a margin around it, 20 km by default, because the nearest station and the fastest road may lie outside.

## 4. Calculation

1. **Distance.** For each residential building, the distance from its wall to the nearest line, in metres, in a projected CRS: the one in which the region publishes its official data, a setting of the run (EPSG:25830 for Asturias). Every layer is reprojected into it. When two line sources are given, the distance to the nearest line in either source is used, and the source and the voltage class of that line are recorded. The distance is measured to the mapped line, that is, to the axis of the line, not to its outermost conductor (ASSUMPTIONS A2).
2. **Distance band.** The distance is placed in a band from `distance_bands.csv`. A band includes its lower boundary and excludes its upper one (`from_m <= distance < to_m`), so a building exactly on a boundary falls into the farther band and every building falls into exactly one band; the last band has no upper boundary. Bands, not a regulatory strip, are the basis of comparison (ASSUMPTIONS A1, A3).
3. **Dwellings.** The number of dwellings of each building, from the buildings layer.
4. **Travel time.** The time for a fire engine to drive from the nearest station to the building along free roads, by day (all stations) and by night (stations staffed 24 h). It is a lower bound: no call handling, no turnout, no snow, no fallen trees.
5. **Urgency class.** From the urgency matrix: distance band × travel-time band → class 1 (first) to 5.
6. **Line sections.** Lines are cut into sections of equal length; each section gets the dwellings near it and the longest travel time among them.
7. **Grid.** Residential buildings are counted by the cells of the European 1 km grid (Grid_ETRS89-LAEA, EPSG:3035); a building belongs to the cell that holds its point on surface. Each cell gets its buildings, its dwellings and its most urgent class.

## 5. Outputs

| # | Output | Format | For whom |
|---|---|---|---|
| 1 | Residential buildings with distance, band, dwellings, travel time, class | GeoPackage | fire service, 112 |
| 2 | Line sections with dwellings nearby, longest travel time, class | GeoPackage | distribution company |
| 3 | Table by sub-area | CSV | municipality |
| 4 | Grid of urgency zones, no individual buildings | GeoPackage and GeoTIFF | municipality, public |
| 5 | Completeness map of the line data | GeoPackage | everyone |
| 6 | Run report: inputs, their dates and versions, tool version, parameters | text | anyone who repeats the run |

## 6. What the tool does not do

- It does not check compliance with ITC-LAT 07: that needs the real conductor geometry and sag.
- It does not say who loses power: that needs the network topology, which is not open.
- It does not assess electromagnetic fields.
- It does not claim that every mapped line is overhead.
- It does not estimate the probability of a line failure.

## 7. Privacy

The building layer stays with whoever runs the tool. Publications carry only totals by territory: the number of dwellings is not shown for cells or sub-areas with fewer than 5 residential buildings. If a table is published together with its totals, more cells are hidden: while a row or a column has exactly one hidden cell, the shown cell with the fewest buildings in it is hidden too, so that no hidden number can be found by subtraction from the total of its row or column.

## 8. Platform

QGIS 3.44 and 4.x. Developed and verified on 4.4, the first long-term release of the 4 series, and checked on 3.44, the long-term release that most organisations run until the 4 series enters the long-term channel (planned for 26 March 2027). A Processing algorithm packaged as a plugin, with no Python dependencies beyond QGIS. Code under GPL-2.0-or-later.

The code has two layers. The **core** holds the rules and calculations that need no map (the regulatory strip, distance bands, voltage parsing, settings, the urgency matrix); it is plain Python with no QGIS imports, so it is tested on its own. The **QGIS layer** reads layers, measures geometry, builds the road graph, writes the outputs and provides the algorithm and the plugin.

## 9. Acceptance

Version 1.0 is accepted when every check in `CHECKS.md` has been run on Lena and reported, and the tool has run on Cabrales without any change to the code.
