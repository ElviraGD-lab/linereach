# Data register

Version 0.20, 2026-12-29. Every source of the tool and of the study built on it: what it is, where it is offered, its licence, the exact attribution and the conditions of use. The first table lists what the tool itself reads; the second, what only the study and its checks use. The last table is filled in when each source is downloaded.

## Sources the tool reads

| # | Source | What we take | Where it is offered | Licence |
|---|---|---|---|---|
| D1 | IDEAS, Principado de Asturias: Unidades Administrativas | municipality boundary; parishes as sub-areas | IDEAS map services | CC BY 4.0 |
| D2 | OpenStreetMap | overhead power lines (`power=line`, `power=minor_line`); roads (`highway=*`), from the same extract and so of the same date | regional extract, Geofabrik | ODbL 1.0 |
| D3 | BTN, IGN | power lines, entity 0710L | CNIG Download Centre | CC BY 4.0 |
| D4 | Dirección General del Catastro, INSPIRE Buildings | buildings: current use, number of dwellings | INSPIRE download service: the feed is organised by territorial office of the cadastre, each file holds one municipality | Cadastre INSPIRE licence 1.0, July 2016 |
| D6 | Fire stations | stations, operating hours and responsible service | our own table, compiled from the list of stations published by SEPA (Servicio de Emergencias del Principado de Asturias) and from the municipal fire services of Oviedo and Gijón; the source and the date it was read are written in each row; the points are taken from OpenStreetMap | ours; as the points come from OpenStreetMap, the table is offered under ODbL 1.0 |

## Sources of the study and its checks

The tool does not read these. They serve the comparison of line maps, the checks in `CHECKS.md` and the preregistered study.

| # | Source | What we take | Where it is offered | Licence |
|---|---|---|---|---|
| D3b | IDEAS, Principado de Asturias: power lines of the 1:5000 topographic map of Asturias (MTA05), flight of 2003 | overhead lines | IDEAS, WFS service "Servicios e Instalaciones", layer `Líneas_eléctricas` | CC BY 4.0, as the service itself states (`AccessConstraints` of its WFS capabilities: "CC BY 4.0 Principado de Asturias"; read on 2026-12-14) |
| D5 | PNOA orthophoto, IGN | background for the distance check and for the places where the line maps disagree | IGN map service (WMS) | CC BY 4.0 |
| D7 | INE, Censos de Población y Viviendas 2021 | number of dwellings by municipality, the independent count for the check "Dwellings" | INE website, municipal results of the census | CC BY 4.0 |
| D8 | openrouteservice, HeiGIT | travel times for the check "Travel time" | public API with a personal key | terms of service of HeiGIT, read on 2026-12-26 (Conditions, D8); the travel times received: CC BY-SA 4.0 |
| D9 | CartoCiudad, IGN | an independent road network, for a sample check of road classes and connections | CNIG Download Centre | not used: no check of the tool needed it, nothing was downloaded |
| D10 | Mapa Forestal de España, MITECO | forest cover, for the share of each route that runs through forest (descriptive) | MITECO download service | not used: the analyses that needed it are not carried out (OSF log, 29 December 2026), nothing was downloaded |

## Attribution

Copied exactly; `<date>` and `<year>` are filled in from the downloaded data.

- D1: `Origen de los datos: Administración del Principado de Asturias, CC BY 4.0 (Unidades Administrativas, <year>)`, linked to [asturias.es](https://www.asturias.es/); the service states no date of last update, so `<year>` is the year in which the data were taken; for the municipal boundaries we add `límites municipales: Instituto Geográfico Nacional (IGN)`, the holder named in the description of that layer
- D2: `© OpenStreetMap contributors`, linked to [openstreetmap.org/copyright](https://www.openstreetmap.org/copyright)
- D3: the data as it is: `BTN 2026 CC-BY 4.0 ign.es`; our results: `Obra derivada de BTN 2026 CC-BY 4.0 ign.es`
- D3b: `Origen de los datos: Administración del Principado de Asturias, CC BY 4.0 (Líneas eléctricas, Mapa Topográfico de Asturias 1:5.000, vuelo 2003)`, linked to [asturias.es](https://www.asturias.es/)
- D4: not required by the licence; we write `Derived from Dirección General del Catastro, INSPIRE Buildings, 2026-08-21`
- D5: the formula from the service description: `CC BY 4.0 scne.es`
- D7: `Elaboración propia con datos extraídos del sitio web del INE: www.ine.es`; the table as it is: `Fuente: Sitio web del INE: www.ine.es`
- D8: as the terms of service ask: `© openrouteservice by HeiGIT | Data from OpenStreetMap`, linked to [openstreetmap.org/copyright](https://openstreetmap.org/copyright); the travel times received are licensed under CC BY-SA 4.0

## Conditions

- **D1, D3, D5.** Any use, commercial included. The attribution is visible next to the data: under a map, an image or a table.
- **D2.** Attribution on every map and table. A database built from these data and given to others is licensed under the ODbL. Maps and tables can carry any licence; on request, the data behind them are offered.
- **D8.** HeiGIT terms of service and plans, read on 2026-12-26 (account.heigit.org, "Terms of Service" and "Plans"). Free Standard plan: Directions V2 at most 2,000 requests a day and 40 a minute; requests are sent at most one every 2 seconds. The terms forbid transmitting personal data: no building, no building identifier and no building coordinate is sent. Each request carries two points only: the fire station and the point on the road where the building is joined to the road network, which is also the end point of the travel time computed by the tool. Results from openrouteservice are licensed under CC BY-SA 4.0; the travel times received are kept with that licence and attribution. HeiGIT advises against openrouteservice as the primary or sole source for emergency routing; it is used here only as an independent check of the tool, never as its input.
- **D7.** Legal notice of the INE website, section "Reutilización de la información contenida en este sitio web", read on 2026-12-29 before the download: statistical information is offered under CC BY 4.0; the source is cited with the formulas above, together with the date of the last update where the original gives one, and nothing may suggest that INE takes part in or supports the reuse.
- **D6.** Our table; its points come from OpenStreetMap, so the table is given under the ODbL 1.0 with the attribution of D2. A row whose hours are `unknown` is not counted as a station staffed 24 h.
- **D4.** Public and commercial use only of information we have transformed. The original files are never redistributed: not in this repository, not on the web, not by any other means. Results are never called "cartografía catastral", "información catastral" or anything that could be confused with them.
- **D3b.** Licence confirmed for this layer on 14 December 2026, which was the first download of this layer: the prototype run of 29 November 2026 asked the service for it, the layer did not load, and the run had no IDEAS line (log of that run: "ideas valid False", 0 features). The service states no date of last update for the layer; the attribution gives the year of the survey flight. As for D1, D3 and D5: any use, with the attribution visible next to the data. The service returns at most 1,000 features per request: the layer is read by the rectangle of the zone, and the number of features received is checked against that limit; where an area holds more, the layer is read with WFS paging (`pagingEnabled`, `pageSize` in the layer address) and the check stays as a safeguard.
- **Data received on request.** The tool reads none. The study preregistered on OSF (doi:10.17605/OSF.IO/2CF6X) also uses one dataset released for reuse, the 112 Asturias incidents (SEPA, extraction of 19.11.2026). It is not an input of the tool and never enters this folder; it is kept, with its conditions and attribution, in the data folder of the book that documents the tool.

## Downloads

| # | File or service | Date of the data | Downloaded | Notes |
|---|---|---|---|---|
| D1 | IDEAS WFS, `UnidadesAdministrativas:Concejos`; the boundary of the municipality is saved as `output/boundary.gpkg` in the workspace | the state of the service on the day of download | 2026-12-12 | 78 municipalities, EPSG:25830; the file is not kept in this folder |
| D1 | IDEAS map service (REST) `UnidadesAdministrativas`, layer 3 `Parroquias`, the parishes of the municipality; saved as `output/parishes.gpkg` in the workspace | the state of the service on the day of download | 2026-12-19 | 24 parishes, EPSG:25830; a statistical map, not an official boundary (description of the layer); the file is not kept in this folder |
| D1 | IDEAS WFS, `UnidadesAdministrativas:Concejos`, and IDEAS map service (REST) `UnidadesAdministrativas`, layer 3 `Parroquias`, for Cabrales (INE 33008); saved as `output/boundary.gpkg` and `output/parishes.gpkg` in the working folder of Cabrales | the state of the services on the day of download | 2026-12-29 | boundary 238.8 km2; 9 parishes; EPSG:25830; the files are not kept in this folder |
| D2 | Geofabrik, extract of Asturias: file `asturias-latest.osm.pbf`, layer `lines` | OpenStreetMap data up to 2026-12-13T21:20:59Z | 2026-12-14 | 36,976,845 bytes; MD5 `621548d1a4e6157a91048d63859c9aab` (as published by Geofabrik); SHA-256 `de3596125e030686ad867f56065e668d8f038eae267aef0a519ce89e519d93f5`; EPSG:4326; kept in `data/` of the workspace, not in this folder |
| D3 | CNIG Download Centre, BTN theme "Energia": file `BTN_T_energia.gpkg`, layer `btn0710l_lin_elec` | release of 26 June 2026 | 2026-12-14 | 18,505 lines for all Spain, EPSG:4258; SHA-256 of the file `824c81f55f50b2e641bf99916d154809cf638b0e9f98a0092695ca5e681b0fc3`; kept in `data/` of the workspace, not in this folder |
| D3b | IDEAS WFS, `ServiciosInstalaciones:Líneas_eléctricas`, read by the rectangle of the 1 km zone | flight of 2003 | 2026-12-14 | 609 features in the rectangle, 381 inside the zone, EPSG:25830; the result is kept in `output/lines.gpkg` of the workspace, not in this folder |
| D3b | IDEAS WFS, `ServiciosInstalaciones:Líneas_eléctricas`, read by the rectangle of the 1 km zone of Cabrales | flight of 2003 | 2026-12-29 | 135 features in the rectangle, 90 inside the zone, EPSG:25830; the result is kept in `output/lines.gpkg` of the working folder of Cabrales, not in this folder |
| D4 | Catastro INSPIRE download service, ATOM feed of territorial office 33 (Oviedo): file `A.ES.SDGC.BU.33033.zip`, layer `building` | release of 21 August 2026 | 2026-12-19 | 5,155 buildings, of which 4,183 residential, EPSG:25830; SHA-256 `dbe62c85a8263a498dbbb9633997303392096f203767df4f2f5676b3fd4239ae`; opened inside the ZIP, never unpacked; kept in `data/` of the working folder of the municipality, not in this folder |
| D4 | Catastro INSPIRE download service, ATOM feed of territorial office 33 (Oviedo): file `A.ES.SDGC.BU.33008.zip` (Cabrales), layer `building` | release of 21 August 2026 | 2026-12-29 | 1,043,131 bytes; 3,562 buildings, of which 3,025 residential, EPSG:25830; SHA-256 `6ea8e8321c697e99ffadd8c973030a89a2664d60d0e0f72666e9e98dcc585372`; opened inside the ZIP, never unpacked; kept in `data/` of the working folder of Cabrales, not in this folder |
| D5 | IGN map service (WMS) `https://www.ign.es/wms-inspire/pnoa-ma`, layer `OI.OrthoimageCoverage`; the flight date and resolution of each part are given by the layer `OI.MosaicElement` of the same service | PNOA máxima actualidad: at the centre of Lena, flight of 2023-09, 0.25 m | 2026-12-22 | viewed through the service; on 22 December 2026 also saved locally, from the same layer at 0.25 m: 100 squares of 400 × 400 m around the buildings of the distance sample, kept in `data/` of the workspace, not in this folder; EPSG:25830; attribution `CC BY 4.0 scne.es`, as the service states (`AccessConstraints`) |
| D6 | `data/fire_stations_asturias.csv` in this folder, 21 rows: the 19 stations of SEPA and the stations of the municipal services of Oviedo and Gijón | operating hours of SEPA read on 2026-12-13 from 112asturias.es (one page per station); Gijón read on 2026-12-26 from gijon.es ("Abierto 24 horas"); Oviedo: oviedo.es gives the address and no hours, written `unknown` | 2026-12-26 | points from the Geofabrik extract of D2 (data up to 2026-12-13): the building of the station where OpenStreetMap has it (centre of its outline), otherwise the place node of the village whose address is given in TED notice 585083-2021 (Cangas del Narcea, Somiedo, Tineo, Valdés; column `location` = `village`); every point checked against the OpenStreetMap object named in its row; the point of Gijón lies 40 m from the coordinates on gijon.es |
| D7 | INE, Censo de Población y Viviendas 2021, municipal results, table "Total viviendas familiares convencionales por tipo de vivienda" (`https://www.ine.es/jaxi/Tabla.htm?tpx=59525`); file `59525.csv`, values separated by `;` | 1 January 2021 | 2026-12-29 | 1,356,480 bytes; all the municipalities of Spain, three rows for each (total, main, not main); Lena (33033): 8,156 dwellings; kept in `data/` of the working folder of the municipality, not in this folder |
| D8 | openrouteservice Directions V2, profile `driving-hgv`, 30 requests for the check "Travel time" (`CHECKS.md`, 26 December 2026) | the state of the service on the day of the requests | 2026-12-26 | terms read on 2026-12-26 (Conditions, D8); address `https://api.heigit.org/openrouteservice/v2/directions/driving-hgv` (api.openrouteservice.org is deprecated and answered HTTP 410); 29 routes, one pair without a route; the times received (CC BY-SA 4.0) are kept in `output/travel_time_check.csv` of the workspace, with the building identifiers, and are not published in this folder |
| D9 | not used | | | |
| D10 | not used | | | |
