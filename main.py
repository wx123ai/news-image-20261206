#!/usr/bin/env python3
"""Entry program for the Dec 6 2026 news-image bounty.

Copies the pre-rendered entry.png (built by render.py) to the output
directory the grader names. Standard library only, no network, no
clock, no randomness: two runs write byte-identical output.
"""
import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    data = SRC.read_bytes()
    if len(data) > MAX_BYTES:
        print(f"entry.png is {len(data)} bytes, over the 1 MiB limit", file=sys.stderr)
        return 1
    if not (data.startswith(PNG_MAGIC) or data.startswith(JPEG_MAGIC)):
        print("entry.png is neither PNG nor JPEG by its first bytes", file=sys.stderr)
        return 1
    if data.startswith(PNG_MAGIC):
        # IHDR: width and height are the first 8 bytes after the 8-byte
        # signature and 8-byte chunk header; must be exactly 1024x1024.
        w, h = struct.unpack(">II", data[16:24])
        if (w, h) != (1024, 1024):
            print(f"entry.png is {w}x{h}, expected 1024x1024", file=sys.stderr)
            return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.png"
    shutil.copyfile(SRC, out)
    written = out.read_bytes()
    if written != data:
        print("output differs from entry.png after copy", file=sys.stderr)
        return 1
    print(f"wrote {out} ({len(written)} bytes, "
          f"sha256 {hashlib.sha256(written).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
