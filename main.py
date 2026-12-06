#!/usr/bin/env python3
"""NI06 v3 entrypoint (stdlib only): copy the committed entry.png to
the grader's output directory, byte for byte, mode 0644."""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if len(sys.argv) > 1:
        out = sys.argv[1]
    if not out:
        out = "out"
    os.makedirs(out, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
