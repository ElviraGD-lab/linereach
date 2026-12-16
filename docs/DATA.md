# Data register

Version 0.10, 2026-12-16. Every source the tool reads: what it is, where it is offered, its licence, the exact attribution and the conditions of use. The last table is filled in when each source is downloaded.

## Sources

| # | Source | What we take | Where it is offered | Licence |
|---|---|---|---|---|
| D1 | IDEAS, Principado de Asturias: Unidades Administrativas | municipality boundary; parishes as sub-areas | IDEAS map services | CC BY 4.0 |
| D2 | OpenStreetMap | overhead power lines (`power=line`, `power=minor_line`); roads (`highway=*`) | regional extract, Geofabrik | ODbL 1.0 |
| D3 | BTN, IGN | power lines, entity 0710L | CNIG Download Centre | CC BY 4.0 |
| D3b | IDEAS, Principado de Asturias: power lines of the 1:5000 topographic map of Asturias (MTA05), flight of 2003 | overhead lines | IDEAS, WFS service "Servicios e Instalaciones", layer `Líneas_eléctricas` | CC BY 4.0, as the service itself states (`AccessConstraints` of its WFS capabilities: "CC BY 4.0 Principado de Asturias"; read on 2026-12-14) |
| D4 | Dirección General del Catastro, INSPIRE Buildings | buildings: current use, number of dwellings | INSPIRE download service, by province | Cadastre INSPIRE licence 1.0, July 2016 |
| D5 | PNOA orthophoto, IGN | background for the distance check | IGN map service (WMS) | CC BY 4.0 |
| D6 | Fire stations | stations and their operating hours | our own table | ours |

## Attribution

Copied exactly; `<date>` and `<year>` are filled in from the downloaded data.

- D1: `Origen de los datos: Administración del Principado de Asturias, CC BY 4.0 (Unidades Administrativas, <year>)`, linked to [asturias.es](https://www.asturias.es/); the service states no date of last update, so `<year>` is the year in which the data were taken; for the municipal boundaries we add `límites municipales: Instituto Geográfico Nacional (IGN)`, the holder named in the description of that layer
- D2: `© OpenStreetMap contributors`, linked to [openstreetmap.org/copyright](https://www.openstreetmap.org/copyright)
- D3: the data as it is: `BTN 2026 CC-BY 4.0 ign.es`; our results: `Obra derivada de BTN 2026 CC-BY 4.0 ign.es`
- D3b: `Origen de los datos: Administración del Principado de Asturias, CC BY 4.0 (Líneas eléctricas, Mapa Topográfico de Asturias 1:5.000, vuelo 2003)`, linked to [asturias.es](https://www.asturias.es/)
- D4: not required by the licence; we write `Derived from Dirección General del Catastro, INSPIRE Buildings, <date>`
- D5: the formula from the service description: `CC BY 4.0 scne.es`

## Conditions

- **D1, D3, D5.** Any use, commercial included. The attribution is visible next to the data: under a map, an image or a table.
- **D2.** Attribution on every map and table. A database built from these data and given to others is licensed under the ODbL. Maps and tables can carry any licence; on request, the data behind them are offered.
- **D4.** Public and commercial use only of information we have transformed. The original files are never redistributed: not in this repository, not on the web, not by any other means. Results are never called "cartografía catastral", "información catastral" or anything that could be confused with them.
- **D3b.** Licence confirmed for this layer on 14 December 2026, which was the first download of this layer: the prototype run of 29 November 2026 asked the service for it, the layer did not load, and the run had no IDEAS line (log of that run: "ideas valid False", 0 features). The service states no date of last update for the layer; the attribution gives the year of the survey flight. As for D1, D3 and D5: any use, with the attribution visible next to the data. The service returns at most 1,000 features per request: the layer is read by the rectangle of the zone, and the number of features received is checked against that limit.
- **Data received on request.** The tool reads none. The study preregistered on OSF (doi:10.17605/OSF.IO/2CF6X) also uses one dataset released for reuse, the 112 Asturias incidents (SEPA, extraction of 19.11.2026). It is not an input of the tool and never enters this folder; it is kept, with its conditions and attribution, in the data folder of the book that documents the tool.

## Downloads

| # | File or service | Date of the data | Downloaded | Notes |
|---|---|---|---|---|
| D1 | IDEAS WFS, `UnidadesAdministrativas:Concejos`; the boundary of the municipality is saved as `output/boundary.gpkg` in the workspace | the state of the service on the day of download | 2026-12-12 | 78 municipalities, EPSG:25830; the file is not kept in this folder |
| D2 | Geofabrik, extract of Asturias: file `asturias-latest.osm.pbf`, layer `lines` | OpenStreetMap data up to 2026-12-13T21:20:59Z | 2026-12-14 | 36,976,845 bytes; MD5 `621548d1a4e6157a91048d63859c9aab` (as published by Geofabrik); SHA-256 `de3596125e030686ad867f56065e668d8f038eae267aef0a519ce89e519d93f5`; EPSG:4326; kept in `data/` of the workspace, not in this folder |
| D3 | CNIG Download Centre, BTN theme "Energia": file `BTN_T_energia.gpkg`, layer `btn0710l_lin_elec` | release of 26 June 2026 | 2026-12-14 | 18,505 lines for all Spain, EPSG:4258; SHA-256 of the file `824c81f55f50b2e641bf99916d154809cf638b0e9f98a0092695ca5e681b0fc3`; kept in `data/` of the workspace, not in this folder |
| D3b | IDEAS WFS, `ServiciosInstalaciones:Líneas_eléctricas`, read by the rectangle of the 1 km zone | flight of 2003 | 2026-12-14 | 609 features in the rectangle, 381 inside the zone, EPSG:25830; the result is kept in `output/lines.gpkg` of the workspace, not in this folder |
| D4 | not yet | | | |
| D5 | not yet | | | |
| D6 | not yet | | | |
