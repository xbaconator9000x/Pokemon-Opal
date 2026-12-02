#!/usr/bin/env python3
"""Reconstruct the original Opal reference ZIP files, checking each SHA-256."""
import hashlib
import json
from pathlib import Path
import os
import tempfile

ROOT = Path(__file__).resolve().parents[1]

def sha256(data):
    return hashlib.sha256(data).hexdigest()

def main():
    records = json.loads((ROOT / "data/references/reference-parts.json").read_text(encoding="utf-8"))
    for record in records:
        dest = ROOT / record["path"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        total = hashlib.sha256()
        count = 0
        temp = None
        try:
            with tempfile.NamedTemporaryFile(dir=dest.parent, prefix=dest.name + ".", delete=False) as out:
                temp = Path(out.name)
                for part in record["parts"]:
                    data = (ROOT / part["path"]).read_bytes()
                    if len(data) != part["size"] or sha256(data) != part["sha256"]:
                        raise ValueError(f"Part failed verification: {part['path']}")
                    out.write(data)
                    total.update(data)
                    count += len(data)
            if count != record["size"] or total.hexdigest() != record["sha256"]:
                raise ValueError(f"Archive failed verification: {record['path']}")
            os.replace(temp, dest)
            print(f"Verified and restored: {record['path']} ({count:,} bytes)")
        finally:
            if temp is not None and temp.exists():
                temp.unlink()

if __name__ == "__main__":
    main()
