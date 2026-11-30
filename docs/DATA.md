# Data register

Every source the tool reads: where it comes from, its licence, and what we found when we actually used it. "Checked" means the data itself was opened on that date.

| Source | What | Access | CRS | Licence | Checked |
|---|---|---|---|---|---|
| IDEAS (Principado de Asturias), `UnidadesAdministrativas:Concejos` | 78 municipality boundaries; field `CODIGO_INE` | WFS 2.0.0, `https://sig.asturias.es/servicios/services/UnidadesAdministrativas/MapServer/WFSServer` | EPSG:25830 | CC BY 4.0 | 29.11.2026 |
| IDEAS, `UnidadesAdministrativas/MapServer/3` (Parroquias) | 859 parishes; fields `concejo`, `code`, `topo_ofi` | ArcGIS REST only (not in the WFS) | EPSG:25830 | CC BY 4.0 | 29.11.2026 |
| OpenStreetMap, power lines | ways `power=line`, `power=minor_line`; `voltage` in volts where tagged | Overpass API | EPSG:4326 | ODbL 1.0 | 29.11.2026 |
| OpenStreetMap, roads and fire stations | `highway=*`, `amenity=fire_station` | Geofabrik regional extract, `asturias-latest.osm.pbf` (36.8 MB), read with the GDAL OSM driver | EPSG:4326 | ODbL 1.0 | 29.11.2026 |
| BTN (IGN/CNIG), `btn0710l_lin_elec` | overhead lines; voltage in 4 classes, complete | file download of the Energía theme (37.7 MB) | EPSG:4258 | CC BY 4.0, "BTN CC-BY 4.0 ign.es" | file of 26.06.2026 |
| Cadastre (D.G. del Catastro), INSPIRE Buildings | buildings; `currentUse`, `numberOfDwellings`, `beginning` | ATOM feed by province, ZIP with GML per municipality | EPSG:25830 for Lena | Cadastre INSPIRE licence, version 1.0 (July 2016): public and commercial use of information we have transformed is allowed; the original files must not be redistributed; results must not be presented as "cadastral information". Read on 30.11.2026 | 29.11.2026 (data of 21.08.2026) |
| SEPA – 112 Asturias | calls by day and municipality, 2012–2026 | received on request; never in git | — | attribution: "Fuente: Servicio de Emergencias del Principado de Asturias (SEPA) – 112 Asturias. Extracción de 19/11/2026." | not used yet |

## Findings from the trial run on Lena (29 November 2026)

1. **Overpass is not reliable for roads.** The power-line query (186 ways) answered at once. The road query for the municipality plus 20 km failed six times on three servers (HTTP 502 and empty answers). The Geofabrik extract worked the first time. Roads are therefore read from a regional extract or from a layer the user supplies.
2. **The Cadastre server's certificate is not trusted by every client.** Its chain ends in the FNMT root "AC RAIZ FNMT-RCM SERVIDORES SEGUROS". The Python of QGIS 4.2.2 run without the window and the system `curl` of macOS both refused it; a client with a fuller certificate store accepted it. Tested again on 30.11.2026 with the network access of QGIS itself (`QgsBlockingNetworkRequest`): the same refusal, "SSL handshake failed: the issuer certificate of a locally looked up certificate could not be found". The tool therefore does not download Cadastre files: it takes a buildings layer as input, and the ZIP of a municipality is downloaded with a web browser. Certificate checking is never switched off.
3. **Parishes are not nested exactly in the municipality boundary.** A spatial "within" test kept 8 of the 24 parishes of Lena; selecting by the `concejo` field kept all 24. The parish layer checked here has no dwellings count: the source of the SADEI count by parish is still to be located.
4. **Cadastre buildings of Lena:** 5155 buildings, 4183 residential, 8196 dwellings, 137 residential buildings with no dwellings recorded, 2 residential buildings outside the IDEAS boundary. Dwellings summed by parish (8192) plus those outside every parish (4) equal the total by building.
5. **Boundary area:** 318.36 km² from the IDEAS geometry in EPSG:25830, against 315.5 km² in a tourism source used earlier. The official figure is 318.196 km² (SADEI, "Evolución de la superficie municipal", state at 1 January 2026; computed from the IGN boundary lines in ETRS89, Lambert azimuthal equal-area projection). The 0.16 km² difference (0.05 %) comes from the projection: UTM zone 30N is not an equal-area projection.
6. **Fire stations in OpenStreetMap** within 20 km: Mieres, Proaza, San Martín del Rey Aurelio and Oviedo; Mieres appears twice (a point and a building). None of the four has opening hours tagged. The user's table of stations remains necessary.
7. **A third line source exists** and was not compared yet: IDEAS `ServiciosInstalaciones:Líneas_eléctricas` (1:5000, flight of 2003, no voltage; fields `COD`, `TIPO`). The type name is written with accents; with them the layer opens in QGIS 4.2.2 over WFS 2.0.0 (30.11.2026: 507 features inside the bounding box of Lena).

## Licence notes

- Results derived from OpenStreetMap data fall under the ODbL when they are published as a database: attribution "© OpenStreetMap contributors" and share-alike. Published maps and aggregate tables need the attribution.
- BTN and IDEAS data need their attribution strings on every map and table.
