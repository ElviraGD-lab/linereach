# Residential buildings of the 78 municipalities of Asturias from the cadastre, in one layer,
# saved to output/buildings.gpkg, and the counts by municipality, output/buildings_by_municipality.csv.
# A building belongs to the municipality in whose cadastre file it is.
# Run it from the Python Console editor (Run Script), with linereach_asturias.qgz open,
# after the script that downloads the cadastre files.
# Data: Dirección General del Catastro, INSPIRE Buildings, release of 21 August 2026.
# Result: Derived from Dirección General del Catastro, INSPIRE Buildings, 2026-08-21

import csv
from pathlib import Path

import processing
from qgis.core import QgsProject, QgsVectorLayer

# Take the data
residential_rule = "\"currentUse\" = '1_residential'"   # our rule: the main use of the building is residential
kept_fields = ["localId", "currentUse", "numberOfDwellings"]
target_crs = "EPSG:25830"                # ETRS89 / UTM zone 30N, metres
project = QgsProject.instance()
folder = Path(project.homePath()) / "data" / "cadastre"
list_file = folder / "downloads.csv"
output_file = Path(project.homePath()) / "output" / "buildings.gpkg"
table_file = Path(project.homePath()) / "output" / "buildings_by_municipality.csv"

# Check the input
if not list_file.exists():
    raise ValueError(f"no file {list_file}: run the script that downloads the cadastre files first")
with open(list_file, newline="", encoding="utf-8") as file:
    downloads = list(csv.DictReader(file))
if len(downloads) != 78:
    raise ValueError(f"{list_file.name} has {len(downloads)} rows, expected 78")
known = project.mapLayersByName("municipalities_78")
if not known:
    raise ValueError("the project has no layer municipalities_78: run the script of the boundary first")
known_codes = {feature["CODIGO_INE"] for feature in known[0].getFeatures()}
if {int(row["ine_code"]) for row in downloads} != known_codes:
    raise ValueError(f"the codes of {list_file.name} are not the codes of the layer municipalities_78: {sorted({int(row['ine_code']) for row in downloads} ^ known_codes)}")

# Select and calculate, file by file
parts = []                               # the residential buildings of each municipality
table = []                               # one row per municipality
for row in downloads:
    cadastre_code = row["file"].split(".")[-2]           # A.ES.SDGC.BU.52024.zip -> 52024
    gml_name = f"A.ES.SDGC.BU.{cadastre_code}.building.gml"
    buildings = QgsVectorLayer(f"/vsizip/{folder / row['file']}/{gml_name}", "buildings", "ogr")
    if not buildings.isValid():
        raise ValueError(f"the layer {gml_name} did not open from {row['file']}")
    for field in kept_fields:
        if field not in buildings.fields().names():
            raise ValueError(f"{gml_name}: no field {field}")
    selected = processing.run("native:extractbyexpression", {
        "INPUT": buildings, "EXPRESSION": residential_rule, "OUTPUT": "memory:"})["OUTPUT"]
    selected_utm = processing.run("native:reprojectlayer", {
        "INPUT": selected, "TARGET_CRS": target_crs, "OUTPUT": "memory:"})["OUTPUT"]
    selected_multi = processing.run("native:promotetomulti", {
        "INPUT": selected_utm, "OUTPUT": "memory:"})["OUTPUT"]
    kept = processing.run("native:retainfields", {
        "INPUT": selected_multi, "FIELDS": kept_fields, "OUTPUT": "memory:"})["OUTPUT"]
    with_code = processing.run("native:fieldcalculator", {
        "INPUT": kept, "FIELD_NAME": "municipality", "FIELD_TYPE": 1,      # 1: whole number
        "FIELD_LENGTH": 5, "FIELD_PRECISION": 0, "FORMULA": row["ine_code"], "OUTPUT": "memory:"})["OUTPUT"]
    parts.append(with_code)
    all_dwellings = sum(feature["numberOfDwellings"] or 0 for feature in buildings.getFeatures())
    dwellings = sum(feature["numberOfDwellings"] or 0 for feature in with_code.getFeatures())
    without = len([feature for feature in with_code.getFeatures() if not feature["numberOfDwellings"]])
    table.append([int(row["ine_code"]), row["name"], buildings.crs().authid(), buildings.featureCount(),
                  with_code.featureCount(), without, dwellings, all_dwellings])

merged = processing.run("native:mergevectorlayers", {
    "LAYERS": parts, "CRS": target_crs, "OUTPUT": "memory:"})["OUTPUT"]
residential_buildings = processing.run("native:retainfields", {
    "INPUT": merged, "FIELDS": kept_fields + ["municipality"], "OUTPUT": "memory:"})["OUTPUT"]
residential_buildings.setName("residential_buildings")

# Check the result
residential = sum(row[4] for row in table)
dwellings = sum(row[6] for row in table)
all_dwellings = sum(row[7] for row in table)
if residential_buildings.featureCount() != residential:
    raise ValueError(f"the layer holds {residential_buildings.featureCount()} buildings, the files gave {residential}")
keys = [(feature["municipality"], feature["localId"]) for feature in residential_buildings.getFeatures()]
if len(set(keys)) != len(keys):
    raise ValueError(f"{len(keys) - len(set(keys))} buildings appear twice in the file of one municipality")
shared = len(keys) - len({identifier for code, identifier in keys})
if {feature["municipality"] for feature in residential_buildings.getFeatures()} != {row[0] for row in table}:
    raise ValueError("the field municipality does not hold the 78 codes")
if residential_buildings.crs().authid() != target_crs:
    raise ValueError(f"residential_buildings is in {residential_buildings.crs().authid()}, expected {target_crs}")
systems = sorted({row[2] for row in table})
print(f"files: {len(table)}, coordinate systems of the files: {systems}")
print(f"buildings of the cadastre: {sum(row[3] for row in table)}; residential: {residential}, of them with no dwelling recorded: {sum(row[5] for row in table)}")
print(f"identifiers that two municipalities both use, for different buildings: {shared}")
print(f"dwellings in residential buildings: {dwellings}; dwellings in other buildings, left out: {all_dwellings - dwellings} ({(all_dwellings - dwellings) / all_dwellings:.2%})")
for code in [33008, 33033]:
    row = next(row for row in table if row[0] == code)
    print(f"  {row[1]} ({row[0]}): {row[4]} residential buildings, {row[6]} dwellings")

# Save
with open(table_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["ine_code", "name", "crs_of_file", "buildings", "residential_buildings", "without_dwellings", "dwellings", "dwellings_all_uses"])
    writer.writerows(sorted(table))
print(f"saved: {table_file.name}, {len(table)} rows")
processing.run("native:package", {
    "LAYERS": [residential_buildings],
    "OUTPUT": str(output_file),
    "OVERWRITE": False,
})
print(f"saved: {output_file.name}, layer {residential_buildings.name()}")
if project.mapLayersByName("residential_buildings"):
    print("the project already has the layer residential_buildings: nothing to add")
else:
    saved_layer = QgsVectorLayer(f"{output_file}|layername=residential_buildings", "residential_buildings", "ogr")
    if not saved_layer.isValid():
        raise ValueError(f"the layer residential_buildings did not open from {output_file.name}")
    project.addMapLayer(saved_layer)
    print(f"added to the project: residential_buildings, {saved_layer.featureCount()} features, {saved_layer.crs().authid()}")
