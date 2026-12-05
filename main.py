#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261204 competition.

Copies the bundled front-page image (entry.png, rendered at build time
with Pillow and DejaVu fonts) to the output directory and sanity-checks
the copy: PNG magic bytes, size and SHA-256 match against the bundled
image, and dimensions within 1024x1024. Any failed check exits loudly.
Python 3 standard library only; no network access.

The output directory comes from the MAKEFUN_OUTPUT_DIR environment
variable and defaults to /output.
"""

import hashlib
import os
import shutil
import struct
import sys

SOURCE_NAME = "entry.png"
MAX_BYTES = 1_048_576  # 1 MiB
MAX_DIMENSION = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("error: %s" % message, file=sys.stderr)
    raise SystemExit(1)


def png_dimensions(data):
    """Read width/height from the IHDR chunk (stdlib only, no Pillow)."""
    if len(data) < 33 or data[12:16] != b"IHDR":
        fail("output has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        fail("bundled image not found: %s" % source)

    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, SOURCE_NAME)
    if os.path.isdir(dest):
        fail("output path %s already exists as a directory" % dest)
    shutil.copyfile(source, dest)

    with open(dest, "rb") as fh:
        data = fh.read()
    if data[:8] != PNG_MAGIC:
        fail("output is not a PNG file")
    if len(data) > MAX_BYTES:
        fail("output is %d bytes, over the 1 MiB limit" % len(data))
    if len(data) != os.path.getsize(source):
        fail("output size does not match the bundled image")
    # Stronger than a size match: the copy must be bit-for-bit the source.
    if sha256_of(dest) != sha256_of(source):
        fail("output bytes differ from the bundled image")
    width, height = png_dimensions(data)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        fail("output is %dx%d px, over the 1024x1024 limit"
             % (width, height))

    print("wrote %s (%d bytes, %dx%d px)" % (dest, len(data), width, height))


if __name__ == "__main__":
    main()
