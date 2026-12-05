#!/usr/bin/env python3
"""Copy entry.png from beside this script to the make.fun output directory."""

import hashlib
import os
import shutil
import sys


def main() -> int:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(script_dir, "entry.png")
    if not os.path.isfile(source):
        print(f"error: entry.png is missing next to main.py: {source}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    destination = os.path.join(output_dir, "entry.png")

    try:
        os.makedirs(output_dir, exist_ok=True)
        shutil.copyfile(source, destination)
        with open(destination, "rb") as copied:
            digest = hashlib.sha256()
            for block in iter(lambda: copied.read(1 << 20), b""):
                digest.update(block)
            digest = digest.hexdigest()
    except OSError as exc:
        print(f"error: could not copy entry.png: {exc}", file=sys.stderr)
        return 1

    print(destination)
    print(f"bytes: {os.path.getsize(destination)}")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
