# Assumptions

Version 0.10, 2026-12-28. Every simplification is recorded here with its reason, the direction in which it biases the result, and the check that can reveal it.

## A1. The regulatory distance is context, not the basis of comparison

RD 223/2008, ITC-LAT 07, section 5.12.2 and table 15 in section 5.2: buildings shall not be built in the overflight strip increased on both sides by `3.3 + Del` metres, with a minimum of 5 m. This gives 5 m for every line up to 220 kV and 6.1 m at 400 kV.

**Decision.** Buildings are compared by distance bands, not by the distance to the edge of this strip: the difference between voltages (1.1 m) is smaller than the positional error of the line data (A3).

**Effect.** None on the numbers. A building in the nearest band is a place to inspect, not a breach of the regulation.

**Check.** None needed: this is a decision.

## A2. Distances are measured from the mapped line, not from the outer conductors

Open data gives one line per route, close to its axis. The conductors hang on crossarms on both sides of it, and no open dataset records the tower geometry.

**Effect.** The real distance to the nearest conductor is shorter: proximity is **understated**, most of all for 220 and 400 kV lines, where the outermost conductor can hang several metres from the axis, more than the 3 m error of A3. Because the voltage class of the nearest line is recorded, results are also reported by voltage class, so the size of this effect can be seen. A correction by a typical crossarm half-width per voltage class becomes a setting only if a documented source for those widths is found; until then the distance stays measured to the axis.

**Check.** Distances, on the PNOA orthophoto.

## A3. A mapped line is a few metres off its real position

BTN specification, section 4.1: root mean square error 3 m, maximum 5 m, measured on clearly identifiable points (at least 40 per MTN50 sheet, against a reference accurate to 50 cm). The specification gives no figure for lines; for lines, above all under forest, the error is probably larger, and where the route is lost in interpretation BTN ends the line at the last visible tower (entity 0710L), so BTN may have gaps under forest. OpenStreetMap states no accuracy. The maps were made at different times (BTN release of June 2026, OpenStreetMap of December 2026, IDEAS 1:5000 flight of 2003): a line built or removed between them is on one map only, which is a difference of date, not an error of position. The maps are not independent either: both BTN and OpenStreetMap are often drawn over the same PNOA orthophotos, so their agreement is not proof of accuracy. Compared in Lena on 15 December 2026, inside the 1 km zone, with a point every 5 m of line: 83.0 % of the length of the BTN lines has an OpenStreetMap line within 5 m and 86.9 % within 10 m; 80.2 % and 84.4 % of the OpenStreetMap length has a BTN line that near. Each map has lines that the other lacks: 29 km of BTN and 36 km of OpenStreetMap have no line of the other map within 10 m. Lena is exploratory in the registered plan of the study (section 10); these figures are not a confirmatory result.

**Decision.** Both sources are used and the nearest line of either counts; the first band is 0–10 m, twice the maximum BTN error; the completeness map (output 5) shows where the sources disagree.

**Effect.** A building near a band boundary may belong to the neighbouring band; the direction is not known in advance.

**Check.** Distances, on the PNOA orthophoto. The comparison of the two sources was made in Lena on 15 December 2026 (above); it is repeated by voltage class, with the second map clipped 10 m wider than the zone so that lines at its edge are not counted as missing, and a sample of the places where the maps disagree is checked on the PNOA orthophoto.

## A4. Not every mapped line is overhead

BTN maps lines on towers or poles and does not capture underground stretches (specification, entity 0710L). In OpenStreetMap, overhead lines are `power=line` and `power=minor_line`; `power=cable` is an insulated cable, by default underground. Ways tagged `power=cable` or `location=underground` are excluded, and so are `line=busbar` and `line=bay`, which are conductors inside substations. The maps also differ in what part of the network they hold: BTN has a class below 100 kV, OpenStreetMap has `power=minor_line`, and the IDEAS 1:5000 map records no voltage and may include village lines on poles. Part of the disagreement between them is therefore a different network, not an error. A map may still show as overhead a line that has been put underground.

**Effect.** Some buried lines may be counted as overhead: proximity is **overstated**, mostly in town centres.

**Check.** Distances, on the PNOA orthophoto: no poles where a line is mapped.

## A5. Dwellings are not people

The cadastre gives dwellings per building. A dwelling usually houses more than one person (Spain, 2021 census: 1.78 inhabitants per dwelling, all dwellings counted, INE); empty and second homes pull the number of people down, care homes and hotels push it up. Some buildings may have no dwellings recorded; how many is counted when the cadastre is downloaded.

**Effect.** Results are in dwellings and are not converted into people.

**Check.** Dwellings, against an independent official count.

## A6. Travel time is a lower bound

Free roads, one speed per road class, no call handling or turnout time, the building joined in a straight line to the nearest node of the road graph that a station reaches (a road end or bend; in Lena the median distance is 10.9 m, and 21 of 4,183 buildings lie more than 100 m from their node). In a storm the real time is longer and some roads are closed. Only fire stations of the service responsible for the municipality are used; in Asturias these are the stations of SEPA and the municipal services of Oviedo and Gijón. Roads and stations are taken within 20 km; the result is recalculated with 30 km, and if any time changes the margin is widened. Buildings that no road reaches are listed one by one, not dropped.

**Effect.** Travel time is **understated**.

**Check.** Travel time: routes by hand and an independent routing engine.

## A7. Road speeds are a setting

The speed for each road class is in `config/road_speeds.csv`, with its source. Speeds are the legal limits for lorries (Reglamento General de Circulación, RGC, articles 48 and 50): the main fire engine, a tanker with a pump, is a lorry. Where an OSM class can be more than one legal road type, the higher limit is taken. Three classes have no legal limit of their own (`living_street`, `service`, `pedestrian`); their values are our choice and the file says so.

Where an OpenStreetMap way carries `maxspeed` lower than the limit of its class, the lower value is used. The speeds are read from the settings file; the code holds none.

**Effect.** Travel time is **understated** wherever the engine drives below the limit, and not evenly: on the autovía the engine drives close to the limit, on narrow mountain roads far below it. The time to the most remote buildings is therefore understated most, and the difference between buildings near help and far from it is compressed. Two exceptions: priority vehicles in an emergency may exceed the limits (RGC article 68), and a paved `track` is counted at the unpaved limit of 30 km/h. There the time may be overstated.

**Check.** Robustness: recalculation with other speeds, lower and higher.

## A8. Buildings belong to the municipality the cadastre assigns them to; the boundary is not exact

The description of the boundary layer (IDEAS, Unidades Administrativas, layer Concejos; geometry of the Instituto Geográfico Nacional) says that the geometry of the boundary lines has, at best, the precision of scale 1:25,000, except where a line has been set out on the ground, and that some lines or stretches may be provisional.

**Decision.** Buildings are taken from the cadastre file of the municipality: the cadastre publishes one file per municipality, so every building belongs to exactly one municipality. The boundary is used to take the lines (with 1 km around it) and to check the buildings.

**Effect.** No building is lost or counted twice between municipalities. Lengths of line reported "inside the boundary" carry the imprecision of the boundary. In Lena, 4 of 4,183 residential buildings (5 dwellings) are not inside the boundary: two cross it, one lies 8.4 m and one 148.1 m beyond it. The last distance is more than the stated precision explains; we do not know why.

**Check.** The number of residential buildings not inside the boundary, printed by the buildings script and stated in the run report.

## A9. The grid is one of many possible grids

The cells are those of the European 1 km grid; a building belongs to the cell that holds its point on surface. Another cell size or another origin would group the same buildings differently, and a hamlet cut by a cell edge may fall below 5 buildings in both cells.

**Effect.** The total of the municipality does not depend on the grid; the value of a single cell does. Cells with fewer than 5 residential buildings carry no numbers, so the dwellings shown on the grid are **fewer** than the dwellings of the municipality; isolated houses, often the farthest from help, are the ones that disappear.

**Check.** Totals: the buildings of all cells add up to the buildings of the layer; the grid script prints how many buildings and dwellings are in the shown cells.
