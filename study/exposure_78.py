# Exposure of the 78 municipalities of Asturias (hypothesis H1 of the LineReach study, before any 112 data):
# for every municipality the dwellings nearer than 25 m and nearer than 10 m to a mapped overhead line,
# with four line inputs, the dwellings in all residential buildings, and the length of line per km2.
# The algorithm "Distance to power lines" of the installed plugin runs four times on all residential buildings;
# the length of line comes from the function of the plugin that makes the completeness map.
# Two tables are written: the complete one, which stays with us, and the public one,
# where a count that rests on 1 to 4 buildings is not shown. The checksum of the complete table is printed.
# Data: Obra derivada de BTN 2026 CC-BY 4.0 ign.es; © OpenStreetMap contributors, openstreetmap.org/copyright;
# Origen de los datos: Administración del Principado de Asturias, CC BY 4.0 (Líneas eléctricas, Mapa Topográfico de Asturias 1:5.000, vuelo 2003;
# Unidades Administrativas, 2026); Derived from Dirección General del Catastro, INSPIRE Buildings.
# Run it from the Python Console editor (Run Script), with linereach_asturias.qgz open.

import csv
import hashlib
from pathlib import Path

import processing
from qgis.core import QgsProject

import linereach                                 # the installed plugin: its settings files and its version
from linereach import linereach_core as core
from linereach import linereach_results

THRESHOLDS_M = [25, 10]     # the registered threshold and the one of the robustness analysis
MIN_BUILDINGS = 5           # a count that rests on fewer buildings is not shown in the public table
RUNS = {"btn_osm": ["lines_btn", "lines_osm"], "osm": ["lines_osm"], "btn": ["lines_btn"], "ideas": ["lines_ideas"]}
REFERENCE = "btn_osm"       # what the tool uses, and what H1 is registered with
PIECE_M = 10                # the lines are cut into pieces of this length
TOLERANCE_M = 10            # an OpenStreetMap piece with a BTN line this near is the same line: counted once
DWELLINGS_FIELD = "numberOfDwellings"
CODE_FIELD = "CODIGO_INE"
NAME_FIELD = "CONCEJO"

# Take the data
project = QgsProject.instance()
project_folder = Path(project.homePath())
plugin_folder = Path(linereach.__file__).parent
bands = core.read_bands(plugin_folder / "config" / "distance_bands.csv")
near_bands = {t: [band.band for band in bands if band.to_m is not None and band.to_m <= t] for t in THRESHOLDS_M}
folder = project_folder / "output" / "exposure"
full_file = folder / "exposure_full.csv"
public_file = folder / "exposure_public.csv"
neighbours_file = folder / "neighbours.csv"

# Check the input
needed = ["residential_buildings", "municipalities_78"]
for line_names in RUNS.values():
    needed += [name for name in line_names if name not in needed]
layers = {}
for name in needed:
    found = project.mapLayersByName(name)
    if not found:
        raise ValueError(f"the project has no layer {name}: run the script that makes it first")
    layers[name] = found[0]
for t in THRESHOLDS_M:
    if not near_bands[t] or max(band.to_m for band in bands if band.band in near_bands[t]) != t:
        raise ValueError(f"no distance band ends at {t} m: the bands are {[(band.from_m, band.to_m) for band in bands]}")
if "municipality" not in layers["residential_buildings"].fields().names():
    raise ValueError("residential_buildings has no field municipality: make the layer with the buildings script")
if full_file.exists() or public_file.exists():
    raise ValueError(f"{folder.name} already holds a table of exposure: move it away first, nothing is written over")
folder.mkdir(exist_ok=True)
municipalities = {feature[CODE_FIELD]: feature for feature in layers["municipalities_78"].getFeatures()}
print(f"plugin {linereach.__name__} from {plugin_folder.name}, bands nearer than: {near_bands}")

# Calculate, part 1: buildings and dwellings near lines, by municipality, four times
totals = {code: [0, 0, 0] for code in municipalities}      # code -> [residential buildings, of them without dwellings, dwellings]
near = {label: {code: {t: [0, 0] for t in THRESHOLDS_M} for code in municipalities} for label in RUNS}   # -> [buildings, dwellings]
for label, line_names in RUNS.items():
    result = processing.run("linereach:distances", {
        "BUILDINGS": layers["residential_buildings"], "LINES": [layers[name] for name in line_names],
        "CRS": "EPSG:25830", "NOTE": f"exposure of the 78 municipalities of Asturias: {label}",
        "OUTPUT": "memory:", "REPORT": str(folder / f"report_{label}.txt")})
    for building in result["OUTPUT"].getFeatures():
        code = building["municipality"]
        dwellings = building[DWELLINGS_FIELD] or 0
        if label == REFERENCE:
            totals[code][0] += 1
            totals[code][1] += 0 if dwellings else 1
            totals[code][2] += dwellings
        for t in THRESHOLDS_M:
            if building["band"] in near_bands[t]:
                near[label][code][t][0] += 1
                near[label][code][t][1] += dwellings
    print(f"run {label}: {result['OUTPUT'].featureCount()} buildings, nearer than 25 m: {sum(near[label][code][25][0] for code in municipalities)} buildings with {sum(near[label][code][25][1] for code in municipalities)} dwellings")

# Calculate, part 2: kilometres of line by municipality, BTN and OpenStreetMap together, a shared stretch counted once
line_km = {}                                     # code -> [BTN, OpenStreetMap, OpenStreetMap with no BTN line near]
for code, municipality in municipalities.items():
    boundary = processing.run("native:extractbyexpression", {
        "INPUT": layers["municipalities_78"], "EXPRESSION": f'"{CODE_FIELD}" = {code}', "OUTPUT": "memory:"})["OUTPUT"]
    box = municipality.geometry().boundingBox().buffered(100)
    near_lines = []
    for name in RUNS[REFERENCE]:
        part = processing.run("native:extractbyextent", {
            "INPUT": layers[name], "EXTENT": box, "CLIP": False, "OUTPUT": "memory:"})["OUTPUT"]
        part.setName(name)
        if part.featureCount():
            near_lines.append(part)
    kilometres = linereach_results.completeness(near_lines, boundary, PIECE_M, TOLERANCE_M)[1] if near_lines else {}
    btn_km = sum(km for (name, on_maps), km in kilometres.items() if name == "lines_btn")
    osm_km = sum(km for (name, on_maps), km in kilometres.items() if name == "lines_osm")
    line_km[code] = [btn_km, osm_km, kilometres.get(("lines_osm", 1), 0)]

# Calculate, part 3: which municipalities are neighbours (they share at least one point of their boundaries)
neighbours = sorted((a, b) for a in municipalities for b in municipalities
                    if a < b and municipalities[a].geometry().intersects(municipalities[b].geometry()))

# Check the result
buildings_total = layers["residential_buildings"].featureCount()
if sum(row[0] for row in totals.values()) != buildings_total:
    raise ValueError("the buildings by municipality do not add up to the layer")
for label in RUNS:
    for code in municipalities:
        b25, b10 = near[label][code][25][0], near[label][code][10][0]
        if not b10 <= b25 <= totals[code][0]:
            raise ValueError(f"{label}, {code}: {b10} buildings below 10 m, {b25} below 25 m, {totals[code][0]} in all")
for code in municipalities:
    for label in ["osm", "btn"]:
        if near[label][code][25][1] > near[REFERENCE][code][25][1]:
            raise ValueError(f"{code}: more dwellings near the lines of {label} alone than near both maps together")
without_neighbour = [code for code in municipalities if not any(code in pair for pair in neighbours)]
if without_neighbour:
    raise ValueError(f"municipalities with no neighbour: {without_neighbour}")

# Save: the complete table
header = ["ine_code", "name", "area_km2", "residential_buildings", "without_dwellings", "dwellings"]
for label in RUNS:
    for t in THRESHOLDS_M:
        header += [f"buildings_{label}_{t}", f"dwellings_{label}_{t}"]
header += ["line_km_btn", "line_km_osm", "line_km_osm_only", "line_km", "line_km_per_km2"]
rows = []
for code in sorted(municipalities):
    area = municipalities[code]["area_km2"]
    row = [code, municipalities[code][NAME_FIELD], f"{area:.3f}"] + totals[code]
    for label in RUNS:
        for t in THRESHOLDS_M:
            row += near[label][code][t]
    btn_km, osm_km, osm_only_km = line_km[code]
    row += [f"{btn_km:.3f}", f"{osm_km:.3f}", f"{osm_only_km:.3f}", f"{btn_km + osm_only_km:.3f}", f"{(btn_km + osm_only_km) / area:.4f}"]
    rows.append(row)
with open(full_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file, lineterminator="\n")
    writer.writerow(header)
    writer.writerows(rows)
checksum = hashlib.sha256(full_file.read_bytes()).hexdigest()

# Save: the public table, where a count that rests on 1 to 4 buildings is not shown
hidden = 0
public_rows = []
for row in rows:
    public = list(row)
    if 0 < row[4] < MIN_BUILDINGS:
        public[4] = "not shown"
        hidden += 1
    position = 6
    for label in RUNS:
        b25, b10 = row[position], row[position + 2]
        hide_25 = 0 < b25 < MIN_BUILDINGS
        hide_10 = 0 < b10 < MIN_BUILDINGS or (not hide_25 and 0 < b25 - b10 < MIN_BUILDINGS)
        if hide_25:
            public[position] = public[position + 1] = "not shown"
        if hide_10:
            public[position + 2] = public[position + 3] = "not shown"
        hidden += 2 * (hide_25 + hide_10)
        position += 4
    public_rows.append(public)
with open(public_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file, lineterminator="\n")
    writer.writerow(header)
    writer.writerows(public_rows)
with open(neighbours_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file, lineterminator="\n")
    writer.writerow(["ine_code_a", "ine_code_b"])
    writer.writerows(neighbours)

dwellings_total = sum(row[2] for row in totals.values())
near_total = sum(near[REFERENCE][code][25][1] for code in municipalities)
km_total = sum(km[0] + km[2] for km in line_km.values())
area_total = sum(municipalities[code]["area_km2"] for code in municipalities)
print(f"municipalities: {len(rows)}; residential buildings {buildings_total}, dwellings {dwellings_total}")
print(f"nearer than 25 m to a line of BTN or OpenStreetMap: {near_total} dwellings, {near_total / dwellings_total:.2%} of all")
print(f"line, BTN and OpenStreetMap together: {km_total:.1f} km on {area_total:.1f} km2, {km_total / area_total:.3f} km per km2")
print(f"pairs of neighbours: {len(neighbours)}")
for code in [33008, 33033]:
    row = next(row for row in rows if row[0] == code)
    print(f"  {row[1]} ({code}): dwellings {row[5]}; nearer than 25 m, dwellings (buildings): " + ", ".join(
        f"{label} {near[label][code][25][1]} ({near[label][code][25][0]})" for label in RUNS) + f"; line {row[-2]} km")
print(f"saved: {full_file.name} ({len(header)} columns), SHA-256 {checksum}")
print(f"saved: {public_file.name}, values not shown: {hidden}; {neighbours_file.name}")
