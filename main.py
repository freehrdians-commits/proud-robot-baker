#!/usr/bin/env python3
"""Proud Robot Baker entry.

Copies the bundled 1024x1024 entry.png (a tiny flour-dusted kitchen robot
proudly hoisting a hilariously lopsided sourdough loaf like a trophy) to
the grader's output directory as entry.png.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path("/output")


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print(f"missing bundled image: {source}", file=sys.stderr)
        return 1
    data = source.read_bytes()
    if not data.startswith(PNG_MAGIC):
        print(f"bundled image is not a PNG: {source}", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"bundled image too large: {len(data)} bytes", file=sys.stderr)
        return 1
    # IHDR width/height sit at bytes 16..24 of every PNG.
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        print(f"bundled image is {width}x{height}, need 1024x1024", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    shutil.copyfile(source, dest)
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
