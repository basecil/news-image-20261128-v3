#!/usr/bin/env python3
"""Ship the finished v3 front page for 28 November 2026.

The page is composed ahead of time (compose.py, same folder) and bundled
here as entry.png. This driver does nothing but check that bundled image
and copy its exact bytes to the output directory, so every run produces
identical output. Standard library only: no network, no clock, no
randomness.
"""

import hashlib
import os
from pathlib import Path

IMAGE = "entry.png"
ENV_OUT = "MAKEFUN_OUTPUT_DIR"
FALLBACK_OUT = "/output"
MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024

PNG_MAGIC = bytes((0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A))
JPEG_MAGIC = bytes((0xFF, 0xD8, 0xFF))


def die(message):
    raise SystemExit(message)


def load_image():
    folder = Path(__file__).resolve().parent
    blob = (folder / IMAGE).read_bytes()
    if not blob:
        die("bundled image is empty")
    if blob[:8] == PNG_MAGIC:
        if blob[12:16] != b"IHDR":
            die("PNG is missing its IHDR chunk")
        wide = int.from_bytes(blob[16:20], byteorder="big")
        tall = int.from_bytes(blob[20:24], byteorder="big")
        if max(wide, tall) > MAX_SIDE:
            die("image is %dx%d, over the %dpx side limit"
                % (wide, tall, MAX_SIDE))
        if blob[-12:] != b"\x00\x00\x00\x00IEND\xae\x42\x60\x82":
            die("PNG is missing its IEND chunk (truncated file)")
    elif blob[:3] != JPEG_MAGIC:
        die("bundled image is neither a whole PNG nor a JPEG")
    if len(blob) > MAX_BYTES:
        die("bundled image is over the 1 MiB limit")
    return blob


def run():
    out_dir = Path(os.environ.get(ENV_OUT, FALLBACK_OUT))
    out_dir.mkdir(parents=True, exist_ok=True)
    blob = load_image()
    target = out_dir / IMAGE
    target.write_bytes(blob)
    if target.read_bytes() != blob:
        die("output did not match the bundled image")
    print("entry written: %s (%d bytes, sha256 %s)"
          % (target, len(blob), hashlib.sha256(blob).hexdigest()))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
