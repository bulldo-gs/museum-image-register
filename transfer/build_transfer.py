"""Package the validated access copies and give the receiver a separate worksheet."""
import csv
import hashlib
import io
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter


register = Path(snakemake.input.register)
images = {Path(path).name: Path(path) for path in snakemake.input.images}
access_by_capture = snakemake.params.access_by_capture
with register.open(encoding="utf-8-sig", newline="") as stream:
    records = list(csv.DictReader(stream))


def entry(path):
    info = ZipInfo("ferry-point-bag/" + path)
    info.compress_type = ZIP_DEFLATED
    info.external_attr = 0o100644 << 16
    return info


def format_manifest(checksums):
    return "".join(f"{checksums[path]}  {path}\n" for path in sorted(checksums)).encode("utf-8")


mapping = io.StringIO(newline="")
writer = csv.writer(mapping, lineterminator="\n")
writer.writerow(["capture", "archive_id", "view", "access_copy"])
for row in records:
    name = access_by_capture[row["capture"]]
    writer.writerow([row["capture"], row["archive_id"], row["view"], "access-copies/" + name])
register_bytes = mapping.getvalue().encode("utf-8")
register_path = "data/accession-register.csv"
payload_hashes = {register_path: hashlib.sha256(register_bytes).hexdigest()}
payload_bytes = len(register_bytes)
with ZipFile(snakemake.output.bag, "w") as archive:
    archive.writestr(entry(register_path), register_bytes)
    for name in sorted(images):
        path = "data/access-copies/" + name
        digest = hashlib.sha256()
        with images[name].open("rb") as source, archive.open(entry(path), "w", force_zip64=True) as dest:
            while chunk := source.read(1024 * 1024):
                digest.update(chunk)
                dest.write(chunk)
                payload_bytes += len(chunk)
        payload_hashes[path] = digest.hexdigest()
    tags = {
        "bagit.txt": b"BagIt-Version: 1.0\nTag-File-Character-Encoding: UTF-8\n",
        "bag-info.txt": (
            "Source-Organization: bulldo.gs\n"
            "External-Description: Fictional Ferry Point Reading Room access copies and accession mapping\n"
            f"Payload-Oxum: {payload_bytes}.{len(payload_hashes)}\n"
        ).encode("utf-8"),
        "manifest-sha256.txt": format_manifest(payload_hashes),
        "LICENSE.txt": Path(snakemake.input.license).read_bytes(),
    }
    for name, content in tags.items():
        archive.writestr(entry(name), content)
    archive.writestr(entry("tagmanifest-sha256.txt"), format_manifest({name: hashlib.sha256(content).hexdigest() for name, content in tags.items()}))

# The receiving record is editable and stays outside the bag's protected payload.
book = Workbook()
book.properties.creator = "bulldo.gs"
book.properties.title = "Ferry Point transfer receipt"
start = book.active
start.title = "Start here"
for line in [
    "Ferry Point Reading Room · receiving register",
    "1. Unzip the bag into a new folder. Validate the complete bag with bagit.py --validate ferry-point-bag.",
    "2. Compute SHA-256 from each received image file. Copy its actual data/ path and checksum to Receive.",
    "3. Match the sender’s accession and view to the image. IDs are text and keep their leading zeroes.",
    "4. Record any discrepancies separately. Preserve the first received copy and request a fresh transfer.",
    "A Match applies to the file on that row. Native validation also covers the accession CSV and tag manifest.",
    "Fictional teaching material by bulldo.gs · MIT · https://github.com/bulldo-gs/museum-image-register",
]:
    start.append([line])
start.column_dimensions['A'].width = 105
sheet = book.create_sheet("Receive")
sheet.append(["Capture", "Archive ID", "View", "Expected access-copy path", "Sender SHA-256", "Received access-copy path", "Received SHA-256", "Receipt"])
for number, row in enumerate(records, start=2):
    path = "data/access-copies/" + access_by_capture[row["capture"]]
    formula = (f'=IF(OR(F{number}="",G{number}=""),"Awaiting check",'
               f'IF(NOT(EXACT(D{number},F{number})),"Check path",'
               f'IF(LOWER(TRIM(G{number}))=E{number},"Match","Check bytes")))')
    sheet.append([row["capture"], row["archive_id"], row["view"], path, payload_hashes[path], None, None, formula])
    sheet.cell(number, 2).number_format = "@"
    for column in [6, 7]:
        sheet.cell(number, column).fill = PatternFill("solid", fgColor="D6ECF7")
for column, width in enumerate([17, 14, 13, 38, 70, 38, 70, 20], start=1):
    sheet.column_dimensions[get_column_letter(column)].width = width
for tab in (start, sheet):
    for cell in tab[1]:
        cell.fill = PatternFill("solid", fgColor="25594D")
        cell.font = Font(name="Arial", bold=True, color="FFFFFF")
        cell.alignment = Alignment(vertical="center")
    tab.row_dimensions[1].height = 25
sheet.freeze_panes = "D2"
book.save(snakemake.output.receipt)
