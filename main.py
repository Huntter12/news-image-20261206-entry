#!/usr/bin/env python3
"""NI06 v6 delivery: copy entry.png beside this file to the output dir.

Stdlib only. No network, no randomness, no time calls.
Writes $MAKEFUN_OUTPUT_DIR/entry.png (default "out"), mode 0644.
Never deletes the output directory itself; only writes the file.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    if len(sys.argv) > 1:
        outdir = sys.argv[1]
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print(f"delivered {dst}")


if __name__ == "__main__":
    main()
