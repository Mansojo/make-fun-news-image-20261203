#!/usr/bin/env python3
"""Place the approved 3 December 2026 news image in the output folder.

The image (entry.png: one 1024x1024 page, 35 verified stories from
Thursday 3 December 2026, site name Vivid Meridian) is drawn beforehand
by draw_v1.py; this entrypoint only copies that approved file into the
directory the grader reads. Standard library only, no network access,
and the copy is verified byte-for-byte before success is reported.
"""

import os
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"


def _die(message):
    print(f"news-image-20261203: {message}", file=sys.stderr)
    return 1


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return _die("MAKEFUN_OUTPUT_DIR is not set")
    source = Path(__file__).resolve().parent / IMAGE_NAME
    if not source.is_file():
        return _die(f"missing source: {source}")
    target = Path(out_dir) / IMAGE_NAME
    target.parent.mkdir(parents=True, exist_ok=True)
    data = source.read_bytes()
    if not data:
        return _die("source image is empty")
    target.write_bytes(data)
    if target.read_bytes() != data:
        return _die("copy does not match source")
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
