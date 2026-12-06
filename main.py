#!/usr/bin/env python3
"""NI06 v2 entrypoint: copy the committed entry.png to the output dir.

Standard library only — the grader runs python:3.13 with nothing
installed. Deterministic: the same bytes are written on every run.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    if len(sys.argv) > 1:
        outdir = sys.argv[1]
    os.makedirs(outdir, exist_ok=True)
    src = HERE / "entry.png"
    dst = Path(outdir) / "entry.png"
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print("wrote %s (%d bytes)" % (dst, dst.stat().st_size))


if __name__ == "__main__":
    main()
