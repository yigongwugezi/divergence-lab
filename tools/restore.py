"""Verify the research release. Extraction is optional and uses a new directory."""
import argparse
import csv
import hashlib
import io
import os
from pathlib import Path, PureWindowsPath
from zipfile import ZipFile

def check(ok, name):
    if not ok:
        raise SystemExit(f"Integrity check failed for {name}")

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("downloads", type=Path)
    cli.add_argument("--extract", type=Path)
    args = cli.parse_args()
    sums = Path(__file__).resolve().parents[1] / "SHA256SUMS"
    archives = []
    for line in sums.read_text(encoding="utf8").splitlines():
        digest, name = line.split()
        item = args.downloads / name
        check(item.is_file() and hashlib.sha256(item.read_bytes()).hexdigest() == digest, name)
        if name[0].isdigit():
            archives.append(item)
    with ZipFile(args.downloads / "manifest.zip") as z:
        rows = csv.DictReader(io.StringIO(z.read("manifest.csv").decode("utf-8-sig")))
        manifest = {row["path"]: row for row in rows}
    count = len(manifest)
    if args.extract:
        if os.name == "nt":
            full = str(args.extract.resolve())
            if not full.startswith("\\\\?\\"):
                full = ("\\\\?\\UNC\\" + full[2:] if full.startswith("\\\\")
                        else "\\\\?\\" + full)
            args.extract = Path(full)
        args.extract.mkdir(parents=True, exist_ok=False)
    for archive in archives:
        with ZipFile(archive) as z:
            for entry in z.infolist():
                name = entry.filename
                path = PureWindowsPath(name)
                check(not path.anchor and ".." not in path.parts and ":" not in name, name)
                row = manifest.pop(name, None)
                check(row and row["archive"] == archive.name, name)
                data = z.read(entry)
                check(hashlib.sha256(data).hexdigest() == row["sha256"], name)
                if args.extract:
                    output = args.extract.joinpath(*path.parts)
                    output.parent.mkdir(parents=True, exist_ok=True)
                    with output.open("xb") as dest:
                        dest.write(data)
        print("OK", archive.name, flush=True)
    check(not manifest, "missing files")
    print("Verified", count, "files")

if __name__ == "__main__":
    main()
