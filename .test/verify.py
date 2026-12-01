"""Rehearse a registrar's two-file handover in an empty temporary project."""
import csv
from hashlib import sha256
from pathlib import Path
from shutil import copytree
from subprocess import run
from tempfile import TemporaryDirectory

source = Path(__file__).resolve().parents[1]

with TemporaryDirectory() as temp:
    project = Path(temp) / "project"
    for folder in ["captures", "config", "workflow", ".test"]:
        copytree(source / folder, project / folder)
    original = {p.name: sha256(p.read_bytes()).hexdigest() for p in (project / "captures").iterdir()}

    def execute(*args):
        return run(["snakemake", "--cores", "1", *args], cwd=project, capture_output=True, text=True)

    conflict = execute("--config", "register=.test/collision.csv")
    assert conflict.returncode and "ARC-007.jpg already maps" in conflict.stdout + conflict.stderr
    assert not (project / "results").exists()
    for view, destination in [("detail", "ARC-014_d.jpg"), ("main", "ARC-014.jpg")]:
        register = project / "config" / "register.csv"
        with register.open(newline="") as file:
            rows = list(csv.DictReader(file))
        rows[1]["view"] = view
        with register.open("w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["capture", "archive_id", "view"])
            writer.writeheader()
            writer.writerows(rows)
        result = execute()
        assert result.returncode == 0, result.stdout + result.stderr
        batch = sha256(register.read_bytes()).hexdigest()[:16]
        outputs = {p.name: sha256(p.read_bytes()).hexdigest() for p in (project / "results" / batch).iterdir()}
        assert outputs == {"ARC-007.jpg": original["east.jpg"], destination: original["desk.jpg"]}
    assert original == {p.name: sha256(p.read_bytes()).hexdigest() for p in (project / "captures").iterdir()}
print("Collision rejected before any copy. Both receiver batches preserve the two original images.")
