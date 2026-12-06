"""NI06 v5 entrypoint (stdlib only).

Copies the pre-rendered entry.png beside this file into
$MAKEFUN_OUTPUT_DIR/entry.png (default "out"), mode 0644.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    shutil.copyfile(SRC, dst)
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
