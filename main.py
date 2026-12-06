#!/usr/bin/env python3
"""Copy the finished front page into the grader's output directory.

Reads entry.png next to this file, checks it is a PNG of exactly
1024x1024 under the 1 MiB cap, and writes it to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output). Standard library
only: no network, no clock, no randomness, so two runs are identical.
"""
import hashlib
import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
LIMIT = 1_048_576
WANT = (1024, 1024)


def fail(msg):
    print(f"entry.png: {msg}", file=sys.stderr)
    return 1


def png_size(data):
    """Return (width, height) from a PNG's IHDR chunk."""
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", data[16:24])


def main():
    try:
        data = SRC.read_bytes()
    except OSError as exc:
        return fail(f"cannot read {SRC}: {exc}")
    if len(data) > LIMIT:
        return fail(f"{len(data)} bytes, over the 1 MiB cap")
    size = png_size(data)
    if size is None:
        return fail("not a PNG by its first bytes")
    if size != WANT:
        return fail(f"is {size[0]}x{size[1]}, expected 1024x1024")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(data)
    if target.read_bytes() != data:
        return fail("written bytes differ from entry.png")
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {target} ({len(data)} bytes, {size[0]}x{size[1]}, "
          f"sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
