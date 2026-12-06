#!/usr/bin/env python3
"""Entry program for the 5 December 2026 news-image bounty.

Validates that the bundled PNG really is 1024x1024 by reading its IHDR
chunk, then copies it byte-for-byte to /output/entry.png (falling back
to ./output/entry.png when /output is not writable).  Standard library
only; the picture itself is drawn by render.py.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "news_20261205.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_size(path):
    """Return (width, height) from the PNG IHDR chunk, or raise."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or not header.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} is not a PNG file")
    chunk_length, chunk_type = struct.unpack(">I4s", header[8:16])
    if chunk_type != b"IHDR" or chunk_length < 13:
        raise ValueError(f"{path} has no valid IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def pick_output():
    """Prefer /output/entry.png; fall back to ./output/entry.png."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "wb") as fh:
            fh.write(b"ok")
        os.remove(probe)
        return "/output/entry.png"
    except OSError:
        fallback_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        return os.path.join(fallback_dir, "entry.png")


def main():
    if not os.path.isfile(SOURCE):
        print(f"missing source image: {SOURCE}", file=sys.stderr)
        return 1
    width, height = png_size(SOURCE)
    if (width, height) != (1024, 1024):
        print(f"expected 1024x1024, got {width}x{height}", file=sys.stderr)
        return 1
    destination = pick_output()
    shutil.copyfile(SOURCE, destination)
    written = os.path.getsize(destination)
    print(f"wrote {written} bytes to {destination} ({width}x{height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
