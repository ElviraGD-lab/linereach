# Asturias as one territory: the 78 municipalities with their area, the boundary of Asturias
# and the zone of 1 km around it, saved to output/boundary.gpkg.
# Run it from the Python Console editor (Run Script), with linereach_asturias.qgz open
# and the municipalities layer in the project.
# Origen de los datos: Administración del Principado de Asturias, CC BY 4.0 (Unidades Administrativas, 2026); límites municipales: Instituto Geográfico Nacional (IGN).
# Margin: LineReach specification, section 3: lines up to 1 km around the municipality.

from pathlib import Path

import processing
from qgis.core import QgsProject, QgsVectorLayer

# Take the data
code_field = "CODIGO_INE"        # INE municipality code
name_field = "CONCEJO"           # name of the municipality
expected = 78                    # municipalities of Asturias
zone_margin_m = 1000
target_crs = "EPSG:25830"        # ETRS89 / UTM zone 30N, metres
project = QgsProject.instance()
output_file = Path(project.homePath()) / "output" / "boundary.gpkg"
layers = project.mapLayersByName("municipalities")

# Check the input
if not layers:
    raise ValueError("the project has no layer municipalities: run the municipalities script first")
municipalities = layers[0]
if not municipalities.isValid():
    raise ValueError("the layer municipalities did not load: check the internet connection")
for field in [code_field, name_field]:
    if field not in municipalities.fields().names():
        raise ValueError(f"municipalities: no field {field}, the fields are {municipalities.fields().names()}")
if municipalities.crs().authid() != target_crs:
    raise ValueError(f"municipalities is in {municipalities.crs().authid()}, expected {target_crs}")
codes = [feature[code_field] for feature in municipalities.getFeatures()]
if len(codes) != expected or len(set(codes)) != expected:
    raise ValueError(f"{len(codes)} features and {len(set(codes))} different codes, expected {expected}")
if not output_file.parent.exists():
    raise ValueError(f"no folder {output_file.parent}: create the folder output in the project folder")

# Select: the code and the name of every municipality, nothing else
kept = processing.run("native:retainfields", {
    "INPUT": municipalities,
    "FIELDS": [code_field, name_field],
    "OUTPUT": "memory:",
})["OUTPUT"]

# Calculate: the area of every municipality, the boundary of all of them together, the zone around it
municipalities_78 = processing.run("native:fieldcalculator", {
    "INPUT": kept,
    "FIELD_NAME": "area_km2",
    "FIELD_TYPE": 0,                     # 0: decimal number
    "FIELD_LENGTH": 12,
    "FIELD_PRECISION": 3,
    "FORMULA": "area($geometry) / 1000000",
    "OUTPUT": "memory:",
})["OUTPUT"]
municipalities_78.setName("municipalities_78")
boundary = processing.run("native:dissolve", {
    "INPUT": municipalities_78,
    "OUTPUT": "memory:",
})["OUTPUT"]
boundary.setName("boundary")
zone = processing.run("native:buffer", {
    "INPUT": boundary,
    "DISTANCE": zone_margin_m,
    "OUTPUT": "memory:",
})["OUTPUT"]
zone.setName("zone_1km")

# Check the result
if boundary.featureCount() != 1 or zone.featureCount() != 1:
    raise ValueError(f"boundary has {boundary.featureCount()} features and zone_1km {zone.featureCount()}, expected 1 and 1")
areas = {feature[code_field]: feature["area_km2"] for feature in municipalities_78.getFeatures()}
sum_km2 = sum(areas.values())
boundary_geometry = next(boundary.getFeatures()).geometry()
boundary_km2 = boundary_geometry.area() / 1_000_000
zone_geometry = next(zone.getFeatures()).geometry()
if abs(sum_km2 - boundary_km2) > 0.5:
    raise ValueError(f"the municipalities add up to {sum_km2:.1f} km2, their common boundary holds {boundary_km2:.1f} km2: they overlap or leave gaps")
if not zone_geometry.contains(boundary_geometry):
    raise ValueError("zone_1km does not contain the boundary")
smallest = min(areas, key=areas.get)
largest = max(areas, key=areas.get)
print(f"municipalities_78: {municipalities_78.featureCount()} features, {sum_km2:.1f} km2 in all; smallest {smallest}: {areas[smallest]:.1f} km2, largest {largest}: {areas[largest]:.1f} km2")
print(f"boundary: {boundary_km2:.1f} km2, {len(boundary_geometry.asGeometryCollection())} parts")
print(f"zone_1km: {zone_geometry.area() / 1_000_000:.1f} km2")

# Save
processing.run("native:package", {
    "LAYERS": [municipalities_78, boundary, zone],
    "OUTPUT": str(output_file),
    "OVERWRITE": False,
})
print(f"saved: {output_file.name}, layers {[layer.name() for layer in [municipalities_78, boundary, zone]]}")
for layer_name in ["zone_1km", "boundary", "municipalities_78"]:
    if project.mapLayersByName(layer_name):
        print(f"the project already has the layer {layer_name}: nothing to add")
    else:
        saved_layer = QgsVectorLayer(f"{output_file}|layername={layer_name}", layer_name, "ogr")
        if not saved_layer.isValid():
            raise ValueError(f"the layer {layer_name} did not open from {output_file.name}")
        project.addMapLayer(saved_layer)
        print(f"added to the project: {layer_name}, {saved_layer.featureCount()} features, {saved_layer.crs().authid()}")
