"""Inventory locally acquired wheels and verify byte integrity before installation.

No package download, installation, credentials, or network operations here.
A trusted manifest must be kept separately; hashes alone do not authenticate
an untrusted package or establish a vulnerability-free dependency set.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def inventory(directory):
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError("Expected a real wheel directory")
    entries = sorted(directory.iterdir())
    if not entries:
        raise ValueError("Empty wheelhouse")
    result = {}
    for path in entries:
        if (path.is_symlink() or not path.is_file() or
                not re.fullmatch(r"[A-Za-z0-9_.+-]+\.whl", path.name)):
            raise ValueError("Wheelhouse must contain only ordinary wheel files")
        result[path.name] = {"sha256": digest(path), "bytes": path.stat().st_size}
    return {"schema": 1, "files": result}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("record", "verify"))
    parser.add_argument("--directory", required=True, type=Path)
    parser.add_argument("--manifest", required=True, type=Path)
    args = parser.parse_args()
    try:
        record = inventory(args.directory)
        if args.command == "record":
            with args.manifest.open("x", encoding="utf-8") as out:
                json.dump(record, out, indent=2)
                out.write("\n")
        elif json.loads(args.manifest.read_text(encoding="utf-8")) != record:
            raise ValueError("Wheelhouse manifest mismatch")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps({"verified_files": len(record["files"]), "operation": args.command}))


if __name__ == "__main__":
    main()
