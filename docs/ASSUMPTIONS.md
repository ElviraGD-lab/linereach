# Assumptions

Version 0.6, 2026-12-16. Every simplification is recorded here with its reason, the direction in which it biases the result, and the check that can reveal it.

## A1. The regulatory distance is context, not the basis of comparison

RD 223/2008, ITC-LAT 07, section 5.12.2 and table 15 in section 5.2: buildings shall not be built in the overflight strip increased on both sides by `3.3 + Del` metres, with a minimum of 5 m. This gives 5 m for every line up to 220 kV and 6.1 m at 400 kV.

**Decision.** Buildings are compared by distance bands, not by the distance to the edge of this strip: the difference between voltages (1.1 m) is smaller than the positional error of the line data (A3).

**Effect.** None on the numbers. A building in the nearest band is a place to inspect, not a breach of the regulation.

**Check.** None needed: this is a decision.

## A2. Distances are measured from the mapped line, not from the outer conductors

Open data gives one line per route, close to its axis. The conductors hang on crossarms on both sides of it, and no open dataset records the tower geometry.

**Effect.** The real distance to the nearest conductor is shorter: proximity is **understated**, most of all for 220 and 400 kV lines.

**Check.** Distances, on the PNOA orthophoto.

## A3. A mapped line is a few metres off its real position

BTN specification, section 4.1: root mean square error 3 m, maximum 5 m. OpenStreetMap states no accuracy. Compared in Lena on 15 December 2026, inside the 1 km zone, with a point every 5 m of line: 83.0 % of the length of the BTN lines has an OpenStreetMap line within 5 m and 86.9 % within 10 m; 80.2 % and 84.4 % of the OpenStreetMap length has a BTN line that near. Each map has lines that the other lacks: 29 km of BTN and 36 km of OpenStreetMap have no line of the other map within 10 m. Lena is exploratory in the registered plan of the study (section 10); these figures are not a confirmatory result.

**Decision.** Both sources are used and the nearest line of either counts; the first band is 0–10 m, twice the maximum BTN error; the completeness map (output 5) shows where the sources disagree.

**Effect.** A building near a band boundary may belong to the neighbouring band; the direction is not known in advance.

**Check.** Distances, on the PNOA orthophoto; the comparison of the two sources when they are downloaded.

## A4. Not every mapped line is overhead

BTN maps lines on towers or poles and does not capture underground stretches (specification, entity 0710L). In OpenStreetMap, overhead lines are `power=line` and `power=minor_line`; `power=cable` is an insulated cable, by default underground. Ways tagged `power=cable` or `location=underground` are excluded. A map may still show as overhead a line that has been put underground.

**Effect.** Some buried lines may be counted as overhead: proximity is **overstated**, mostly in town centres.

**Check.** Distances, on the PNOA orthophoto: no poles where a line is mapped.

## A5. Dwellings are not people

The cadastre gives dwellings per building. An occupied dwelling usually houses more than one person (Spain, 2021 census: 1.78 inhabitants per dwelling, INE); empty and second homes pull the number of people down, care homes and hotels push it up. Some buildings may have no dwellings recorded; how many is counted when the cadastre is downloaded.

**Effect.** Results are in dwellings and are not converted into people.

**Check.** Dwellings, against an independent official count.

## A6. Travel time is a lower bound

Free roads, one speed per road class, no call handling or turnout time, no one-way rules yet, the building joined to the nearest road in a straight line. In a storm the real time is longer and some roads are closed.

**Effect.** Travel time is **understated**.

**Check.** Travel time: routes by hand and an independent routing engine.

## A7. Road speeds are a setting

The speed for each road class is in `config/road_speeds.csv`, with its source. Speeds are the legal limits for lorries (Reglamento General de Circulación, RGC, articles 48 and 50): the main fire engine, a tanker with a pump, is a lorry. Where an OSM class can be more than one legal road type, the higher limit is taken. Two classes have no legal limit of their own (`living_street`, `service`); their values are our choice and the file says so.

**Effect.** Travel time is **understated** wherever the engine drives below the limit. Two exceptions: priority vehicles in an emergency may exceed the limits (RGC article 68), and a paved `track` is counted at the unpaved limit of 30 km/h. There the time may be overstated.

**Check.** Robustness: recalculation with other speeds, lower and higher.
