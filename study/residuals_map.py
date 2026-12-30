# Map of the Pearson residuals of the secondary model of the LineReach study (exploratory; analysis plan, section 13, item 6):
# where the municipalities had more line-related 112 incidents than the model expects, and where fewer.
# The layer is saved to output/exposure/h1_residuals.gpkg and the picture to output/exposure/h1_residuals_map.png.
# Run it from the Python Console editor (Run Script), with linereach_asturias.qgz open,
# after h1_residuals.py has written output/exposure/h1_residuals.csv.
# Data: Servicio de Emergencias del Principado de Asturias (SEPA) - 112 Asturias; Obra derivada de BTN 2026 CC-BY 4.0 ign.es;
# © OpenStreetMap contributors; Derived from Dirección General del Catastro, INSPIRE Buildings;
# Origen de los datos: Administración del Principado de Asturias, CC BY 4.0 (Unidades Administrativas, 2026); límites municipales: Instituto Geográfico Nacional (IGN).

import csv
from pathlib import Path

import processing
from qgis.core import (QgsFeature, QgsFillSymbol, QgsGraduatedSymbolRenderer, QgsMapRendererParallelJob, QgsMapSettings,
                       QgsProject, QgsRendererRange, QgsVectorLayer)
from qgis.PyQt.QtCore import QSize
from qgis.PyQt.QtGui import QColor

CLASSES = [(-99, -1, "#2166ac", "below -1"), (-1, -0.5, "#92c5de", "-1 to -0.5"), (-0.5, 0.5, "#f7f7f7", "-0.5 to 0.5"),
           (0.5, 1, "#f4a582", "0.5 to 1"), (1, 99, "#b2182b", "above 1")]      # blue: fewer incidents than expected; red: more

# Take the data
project = QgsProject.instance()
folder = Path(project.homePath()) / "output" / "exposure"
table_file = folder / "h1_residuals.csv"
layer_file = folder / "h1_residuals.gpkg"
picture_file = folder / "h1_residuals_map.png"
found = project.mapLayersByName("municipalities_78")

# Check the input
if not found:
    raise ValueError("the project has no layer municipalities_78")
if not table_file.exists():
    raise ValueError(f"no file {table_file.name}: run h1_residuals.py first")
if layer_file.exists() or picture_file.exists():
    raise ValueError("the map of residuals is already there: move it away first, nothing is written over")
with open(table_file, newline="", encoding="utf-8") as file:
    residual = {int(row["ine_code"]): float(row["pearson_residual"]) for row in csv.DictReader(file)}
codes = {feature["CODIGO_INE"] for feature in found[0].getFeatures()}
if set(residual) != codes:
    raise ValueError("the codes of the table are not the codes of the layer municipalities_78")

# Calculate: the municipalities with their residual
with_residual = QgsVectorLayer("MultiPolygon?crs=EPSG:25830&field=CODIGO_INE:integer&field=residual:double", "h1_residuals", "memory")
copies = []
for municipality in found[0].getFeatures():
    copy = QgsFeature(with_residual.fields())
    copy.setGeometry(municipality.geometry())
    copy.setAttributes([municipality["CODIGO_INE"], residual[municipality["CODIGO_INE"]]])
    copies.append(copy)
with_residual.dataProvider().addFeatures(copies)

# Save
processing.run("native:package", {"LAYERS": [with_residual], "OUTPUT": str(layer_file), "OVERWRITE": False})
layer = QgsVectorLayer(f"{layer_file}|layername=h1_residuals", "h1_residuals", "ogr")
if not layer.isValid() or layer.featureCount() != len(codes):
    raise ValueError(f"the layer h1_residuals did not open from {layer_file.name}")
ranges = []
for low, high, colour, label in CLASSES:
    symbol = QgsFillSymbol.createSimple({"color": colour, "outline_color": "#666666", "outline_width": "0.2"})
    ranges.append(QgsRendererRange(low, high, symbol, label))
layer.setRenderer(QgsGraduatedSymbolRenderer("residual", ranges))
project.addMapLayer(layer)
for low, high, colour, label in CLASSES:
    print(f"  {label}: {len([value for value in residual.values() if low <= value < high])} municipalities")

# The picture
settings = QgsMapSettings()
settings.setLayers([layer])
settings.setDestinationCrs(layer.crs())
extent = layer.extent()
extent.scale(1.05)
settings.setExtent(extent)
settings.setOutputSize(QSize(1600, 800))
settings.setBackgroundColor(QColor("white"))
job = QgsMapRendererParallelJob(settings)
job.start()
job.waitForFinished()
if not job.renderedImage().save(str(picture_file)):
    raise ValueError(f"the picture {picture_file.name} was not saved")
print(f"saved: {layer_file.name}, layer h1_residuals, {layer.featureCount()} features; {picture_file.name}")
