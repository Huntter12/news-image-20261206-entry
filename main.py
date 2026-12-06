"""Copy the pre-rendered front-page PNG next to this script to the output dir.

The image itself (entry.png, 1024x1024) is committed in this repository.
This program does no drawing and no recompression: it verifies the PNG
magic bytes and copies the file byte-for-byte, so the output is
bit-identical to the committed image.

Standard library only: nothing is installed before this program runs.
"""

import hashlib
import os
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    try:
        source = Path(__file__).resolve().parent / "entry.png"
        data = source.read_bytes()
    except OSError as exc:
        print(f"error: cannot read {source}: {exc}", file=sys.stderr)
        return 1

    if data[:8] != PNG_MAGIC:
        print("error: entry.png does not start with the PNG magic bytes",
              file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    destination = out_dir / "entry.png"
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
        os.chmod(destination, 0o644)
    except OSError as exc:
        print(f"error: cannot write {destination}: {exc}", file=sys.stderr)
        return 1

    digest = hashlib.md5(data).hexdigest()
    print(f"wrote {destination}: {len(data)} bytes, md5={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
