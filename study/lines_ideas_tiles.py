# Power lines of the 1:5000 map of Asturias (IDEAS) for the whole of Asturias, added to output/lines.gpkg.
# The service gives at most 1000 features per request, so the zone is read tile by tile;
# a tile that reaches the limit is cut into four smaller ones and read again.
# Run it from the Python Console editor (Run Script), with linereach_asturias.qgz open
# and the layer zone_1km in the project. The service needs the internet.
# Origen de los datos: Administración del Principado de Asturias, CC BY 4.0 (Líneas eléctricas, Mapa Topográfico de Asturias 1:5.000, vuelo 2003)

from pathlib import Path

import processing
from qgis.core import QgsFeature, QgsFeatureRequest, QgsGeometry, QgsProject, QgsRectangle, QgsVectorLayer

# Take the data
url = "https://sig.asturias.es/servicios/services/ServiciosInstalaciones/MapServer/WFSServer"
type_name = "ServiciosInstalaciones:Líneas_eléctricas"
id_field = "objectid"                    # the number of a line in the service
service_limit = 1000                     # the service gives at most 1000 features per request
tile_m = 20000                           # side of the first tiles, metres
target_crs = "EPSG:25830"                # ETRS89 / UTM zone 30N, metres
project = QgsProject.instance()
output_file = Path(project.homePath()) / "output" / "lines.gpkg"
zones = project.mapLayersByName("zone_1km")
uri = f"url='{url}' typename='{type_name}' srsname='{target_crs}' version='2.0.0' restrictToRequestBBOX='1'"

# Check the input
if not zones:
    raise ValueError("the project has no layer zone_1km: run the script of the boundary first")
zone = zones[0]
if zone.crs().authid() != target_crs:
    raise ValueError(f"zone_1km is in {zone.crs().authid()}, expected {target_crs}")
ideas = QgsVectorLayer(uri, "ideas_asturias", "WFS")
if not ideas.isValid():
    raise ValueError(f"the layer {type_name} did not open: check the internet and the name of the layer")
if ideas.crs().authid() != target_crs:
    raise ValueError(f"{type_name} came in {ideas.crs().authid()}, expected {target_crs}")
if id_field not in ideas.fields().names():
    raise ValueError(f"{type_name}: no field {id_field}, the fields are {ideas.fields().names()}")
in_service = ideas.featureCount()
print(f"{ideas.name()}: {in_service} features in the service, {ideas.crs().authid()}")

# Select: tile by tile
zone_geometry = next(zone.getFeatures()).geometry()
extent = zone.extent()
tiles = []                               # rectangles still to read
x = extent.xMinimum()
while x < extent.xMaximum():
    y = extent.yMinimum()
    while y < extent.yMaximum():
        tiles.append(QgsRectangle(x, y, x + tile_m, y + tile_m))
        y += tile_m
    x += tile_m
first_tiles = len(tiles)
found = {}                               # number of the line -> the line
requests = 0
cut = 0                                  # tiles that reached the limit and were cut into four
while tiles:
    tile = tiles.pop()
    if not zone_geometry.intersects(QgsGeometry.fromRect(tile)):
        continue
    features = list(ideas.getFeatures(QgsFeatureRequest().setFilterRect(tile)))
    requests += 1
    if len(features) >= service_limit:
        cut += 1
        middle_x = (tile.xMinimum() + tile.xMaximum()) / 2
        middle_y = (tile.yMinimum() + tile.yMaximum()) / 2
        tiles.append(QgsRectangle(tile.xMinimum(), tile.yMinimum(), middle_x, middle_y))
        tiles.append(QgsRectangle(middle_x, tile.yMinimum(), tile.xMaximum(), middle_y))
        tiles.append(QgsRectangle(tile.xMinimum(), middle_y, middle_x, tile.yMaximum()))
        tiles.append(QgsRectangle(middle_x, middle_y, tile.xMaximum(), tile.yMaximum()))
        continue
    for feature in features:
        found[feature[id_field]] = feature
print(f"tiles of {tile_m / 1000:.0f} km: {first_tiles}, requests: {requests}, tiles cut into four: {cut}, different lines received: {len(found)}")

# Calculate: one layer from what was received, cut to the zone
received = QgsVectorLayer(f"MultiLineString?crs={target_crs}", "ideas_received", "memory")
received.dataProvider().addAttributes(ideas.fields().toList())
received.updateFields()
copies = []
for feature in found.values():
    copy = QgsFeature(received.fields())
    copy.setAttributes(feature.attributes())
    copy.setGeometry(feature.geometry())
    copies.append(copy)
received.dataProvider().addFeatures(copies)
lines_ideas = processing.run("native:clip", {
    "INPUT": received,
    "OVERLAY": zone,
    "OUTPUT": "memory:",
})["OUTPUT"]
lines_ideas.setName("lines_ideas")
total_km = sum(feature.geometry().length() for feature in lines_ideas.getFeatures()) / 1000
touching = len([feature for feature in found.values() if feature.geometry().intersects(zone_geometry)])

# Check the result
if received.featureCount() != len(found):
    raise ValueError(f"{len(found)} lines received, {received.featureCount()} in the layer made from them")
if len(found) > in_service:
    raise ValueError(f"{len(found)} different lines received, the service says it holds {in_service}")
if lines_ideas.featureCount() != touching:
    raise ValueError(f"the clip gave {lines_ideas.featureCount()} features, but {touching} of the lines received touch the zone")
if lines_ideas.crs().authid() != target_crs:
    raise ValueError(f"lines_ideas is in {lines_ideas.crs().authid()}, expected {target_crs}")
print(f"lines_ideas: {lines_ideas.featureCount()} features, {lines_ideas.crs().authid()}, {total_km:.1f} km; lines of the service outside the zone: {in_service - touching}")

# Save
processing.run("native:package", {
    "LAYERS": [lines_ideas],
    "OUTPUT": str(output_file),
    "OVERWRITE": False,
})
print(f"saved: {output_file.name}, layer {lines_ideas.name()}")
if project.mapLayersByName("lines_ideas"):
    print("the project already has the layer lines_ideas: nothing to add")
else:
    saved_layer = QgsVectorLayer(f"{output_file}|layername=lines_ideas", "lines_ideas", "ogr")
    if not saved_layer.isValid():
        raise ValueError(f"the layer lines_ideas did not open from {output_file.name}")
    project.addMapLayer(saved_layer)
    print(f"added to the project: lines_ideas, {saved_layer.featureCount()} features, {saved_layer.crs().authid()}")
