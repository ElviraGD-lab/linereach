# Buildings of the cadastre for the 78 municipalities of Asturias: the ZIP files of the INSPIRE download service,
# saved to data/cadastre, and the list of what was downloaded, data/cadastre/downloads.csv.
# A file that is already in the folder is not downloaded again.
# Run it from the Python Console editor (Run Script), with linereach_asturias.qgz open.
# Data: Dirección General del Catastro, INSPIRE Buildings. The files are not redistributed.

import csv
import hashlib
import re
import ssl
import urllib.parse
import urllib.request
from pathlib import Path

import certifi
from qgis.core import QgsProject

FEED = "https://www.catastro.hacienda.gob.es/INSPIRE/buildings/{office}/ES.SDGC.bu.atom_{office}.xml"
OFFICES = [33, 52]          # territorial offices of the cadastre that hold Asturias: Oviedo and Gijón
MUNICIPALITIES = 78         # what we expect to find in the two feeds together
CAPITAL = {900: 44}         # the cadastre gives the capital of the province the number 900; for INE Oviedo is 33044

# Take the data
project = QgsProject.instance()
folder = Path(project.homePath()) / "data" / "cadastre"
list_file = folder / "downloads.csv"
trusted = ssl.create_default_context(cafile=certifi.where())   # the list of certificate authorities that comes with QGIS


def fetch(url: str) -> bytes:
    """What the server answers at this address. Spaces and letters like Ñ in the address are written as codes first."""
    address = urllib.parse.quote(url, safe=":/")
    return urllib.request.urlopen(address, context=trusted, timeout=300).read()


# Check the input
if not folder.exists():
    raise ValueError(f"no folder {folder}: create data/cadastre in the project folder")

# Select: one entry of a feed is one municipality
entries = []                # (INE code, name, address of the ZIP file, date of the release)
for office in OFFICES:
    feed = fetch(FEED.format(office=office)).decode("iso-8859-1")
    for entry in re.findall(r"<entry>(.*?)</entry>", feed, re.DOTALL):
        title = re.search(r"<title>\s*(\d{5})-(.*?) buildings", entry)
        link = re.search(r'href="([^"]+\.zip)"', entry)
        updated = re.search(r"<updated>(\d{4}-\d{2}-\d{2})", entry)
        if not (title and link and updated):
            raise ValueError(f"an entry of the feed of office {office} is not as expected: {entry[:200]}")
        number = int(title.group(1)[2:])                # 52024 is Gijón: 24, and 33024 in the codes of INE
        ine_code = 33000 + CAPITAL.get(number, number)
        entries.append((ine_code, title.group(2).strip(), link.group(1), updated.group(1)))
entries.sort()
codes = [entry[0] for entry in entries]
if len(entries) != MUNICIPALITIES or len(set(codes)) != MUNICIPALITIES:
    raise ValueError(f"{len(entries)} entries and {len(set(codes))} different codes, expected {MUNICIPALITIES}")
print(f"feeds of offices {OFFICES}: {len(entries)} municipalities, releases {sorted({entry[3] for entry in entries})}")

# Calculate: download what is not there yet, and take size and checksum of every file
rows = []
downloaded = 0
for ine_code, name, url, release in entries:
    target = folder / url.rsplit("/", 1)[1]
    if not target.exists():
        target.write_bytes(fetch(url))
        downloaded += 1
    content = target.read_bytes()
    rows.append([ine_code, name, target.name, release, len(content), hashlib.sha256(content).hexdigest()])

# Check the result
for row in rows:
    if row[4] < 1000 or not (folder / row[2]).read_bytes().startswith(b"PK"):
        raise ValueError(f"{row[2]} is not a ZIP file: {row[4]} bytes")
total_mb = sum(row[4] for row in rows) / 1_000_000
print(f"files: {len(rows)}, downloaded now: {downloaded}, {total_mb:.1f} MB in all")
print(f"smallest: {min(rows, key=lambda row: row[4])[1:5:3]}, largest: {max(rows, key=lambda row: row[4])[1:5:3]}")

# Save
with open(list_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["ine_code", "name", "file", "release", "bytes", "sha256"])
    writer.writerows(rows)
print(f"saved: {list_file.name}, {len(rows)} rows")
