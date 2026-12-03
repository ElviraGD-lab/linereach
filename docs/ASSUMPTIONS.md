# Assumptions

Every simplification is recorded here with its reason and the direction in which it biases the result. A1 to A3 continue the assumptions first written on 15 September 2026 in the earlier working repository of this project.

## A1. The regulatory distance is context, not the basis of comparison

RD 223/2008, ITC-LAT 07, section 5.12.2 and table 15 in section 5.2 (BOE-A-2008-5269, consolidated text, <https://www.boe.es/eli/es/rd/2008/02/15/223/con>; explained in the Guía Técnica de Aplicación, April 2019, rev. 2): buildings shall not be built in the overflight strip increased on both sides by `3.3 + Del` metres, with a minimum of 5 m. With Del from table 15 this gives 5 m for every voltage up to 220 kV and 6.1 m at 400 kV.

**Decision.** The tool does not compare buildings by their distance to the edge of this strip. The difference between voltages (1.1 m) is smaller than the positional error of the line data (A3), so such a comparison would claim a precision the data does not have.

**Effect.** A building in the nearest band is a place to inspect, not a breach of the regulation.

## A2. Distances are measured from the mapped line, not from the outer conductors

The overflight strip is defined by the outermost conductors at their maximum swing (wind of 120 km/h at +15 ºC). Open data gives only one line per route, close to its axis. Conductor spread depends on tower geometry, which no open dataset records.

**Effect.** The real distance from a building to the nearest conductor is shorter than the one computed. The tool **understates** proximity, most of all for 220 and 400 kV lines, whose crossarms are widest.

## A3. Line data: position is good where a line is mapped; completeness is the main error

Trial run on Lena, 29 November 2026 (OpenStreetMap of that day; BTN file of 26 June 2026). Points every 50 m along each source, distance to the nearest line of the other source:

| | Median | 75 % within | Within 5 m | Within 25 m | No line of the other source within 100 m |
|---|---|---|---|---|---|
| BTN → OSM | 1.2 m | 2.9 m | 82.6 % | 88.6 % | 9.4 % |
| OSM → BTN | 1.2 m | 3.1 m | 81.7 % | 89.2 % | 5.2 % |

Total length inside the municipality is almost the same (OSM 205.1 km, BTN 202.5 km), but they are partly different lines. Residential buildings within 25 m of a line: 153 by OSM, 156 by BTN, only 81 in both, 228 in either.

**Decision.** Both sources are used together and the nearest line of either counts. The first band is 0–10 m, wider than the positional agreement and the BTN specification (root mean square error 3 m, maximum 5 m; IGN, *Base Topográfica Nacional (BTN). Especificaciones*, section 4.1, <https://www.ign.es/resources/docs/IGNCnig/BTN/ESPBTN.pdf>). The completeness map (output 5) shows where the sources disagree.

**Limits of this evidence.** Agreement between two sources is not accuracy against the ground: both may come from the same imagery. One municipality only. The orthophoto check in `CHECKS.md` is the independent test.

## A4. Not every mapped line is overhead

OSM in Asturias almost never records `location`; BTN captures overhead lines only, by its specification, and cannot tell "underground line" from "no line". Ways tagged `power=cable` or `location=underground` are excluded.

**Effect.** Some buried cable may be counted as overhead. Overstates proximity in town centres.

## A5. Dwellings are not people

The cadastre gives dwellings per building. Empty and second homes make people fewer than dwellings in villages; care homes and hotels make them more. In the trial run 137 of 4183 residential buildings had no dwellings recorded.

## A6. Travel time is a lower bound

Free roads, one speed per road class, no call handling or turnout time, no one-way rules yet, the building joined to the nearest road in a straight line. In a storm the real time is longer and some roads are closed.

## A7. Road speeds are set by the user

The values in `config/road_speeds.csv` are starting values for a heavy vehicle on mountain roads. They are not measured. The robustness check in `CHECKS.md` recalculates with other speeds.
