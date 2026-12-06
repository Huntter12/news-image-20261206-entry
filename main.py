#!/usr/bin/env python3
"""NI06 v4 entrypoint: copy entry.png beside this file to the output dir.

Standard library only. No network, no randomness, no time calls.
Writes $MAKEFUN_OUTPUT_DIR/entry.png (default "out"), mode 0644.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(outdir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(outdir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print("wrote %s" % dst)


if __name__ == "__main__":
    sys.exit(main())
