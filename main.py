#!/usr/bin/env python3
"""news-image-20261203 entrypoint: copy entry.png to the output dir.

THE WORLD IN ONE DAY — Thursday, 3 December 2026 (35 stories).
Site name: Vivid Meridian. Lead: tanker hits mine in Hormuz.
Deterministic: two runs write identical bytes. Stdlib only, no network.
The image itself is pre-drawn; this script only places the approved file.
"""

import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    if not os.path.isfile(src):
        print(f"missing source: {src}", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Guard against a truncated copy: the output must be byte-identical.
    if os.path.getsize(dst) != os.path.getsize(src):
        print("copy incomplete", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
