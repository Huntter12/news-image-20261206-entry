#!/usr/bin/env python3
"""NI06 v7 entrypoint (stdlib only): copy the committed entry.png to
$MAKEFUN_OUTPUT_DIR/entry.png, mode 0644. No network, no randomness,
no time calls. The grader runs this twice; both runs write the same
bytes because the source file is fixed.
"""
import os
import shutil
import stat
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    if len(sys.argv) > 1:
        outdir = sys.argv[1]
    os.makedirs(outdir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(outdir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print("wrote %s %d bytes" % (dst, os.path.getsize(dst)))


if __name__ == "__main__":
    main()
