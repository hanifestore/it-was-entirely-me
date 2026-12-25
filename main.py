#!/usr/bin/env python3
"""Caught Red-Pawed: The Guilty Dog Christmas Picture Contest.

The picture: a golden retriever sits bolt upright in a crooked Santa
hat, front paws placed very neatly like a good boy, wide guilty eyes
and gravy smeared round his muzzle. Beside him: the picked-clean
turkey carcass, an overturned gravy boat and cranberry bowl, scattered
roast potatoes and Brussels sprouts, gold tinsel round his neck, a
turkey bone still clutched in one hind paw, and a trail of gravy
pawprints leading straight to his paws.

Composition follows the judge's order: instant laugh first (the
fake-innocent pose against overwhelming evidence), story at a glance
second (ruined Christmas dinner, carcass, spills), the guilty
expression third (ears down, nervous grin, sideways eyes), craft last
(warm Christmas-tree light, festive but uncluttered background, no
text, readable at thumbnail size).

The rendered picture ships beside this program as entry.jpg
(1024x1024 JPEG). This program validates it against the gate -- whole
JPEG, exactly 1024x1024, at most 512 KiB, pinned by sha256 -- and
writes it unchanged to /output/entry.png. Standard library only, no
network, fully deterministic: two runs write byte-identical files.
"""

import hashlib
import os
import struct
import sys

MAX_BYTES = 512 * 1024
WIDTH = 1024
HEIGHT = 1024
EXPECTED_SHA256 = "fd5744bab07d920916a84afe9c0a1787715bb9a9b59b4bf1b6ac30d1faeaecd2"
SOURCE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
OUTPUT_PATH = "/output/entry.png"


def jpeg_dimensions(data):
    """Return (width, height) from the JPEG start-of-frame segment."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG: missing start-of-image marker")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG segment marker")
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
            return width, height
        if marker == 0xD9 or marker == 0xDA:
            break
        length = struct.unpack(">H", data[pos + 2 : pos + 4])[0]
        pos += 2 + length
    raise ValueError("no start-of-frame segment found")


def main():
    with open(SOURCE_PATH, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.jpg is {len(data)} bytes, gate is {MAX_BYTES}")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("not a whole JPEG: missing end-of-image marker")
    width, height = jpeg_dimensions(data)
    if (width, height) != (WIDTH, HEIGHT):
        raise ValueError(f"expected {WIDTH}x{HEIGHT}, got {width}x{height}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"entry.jpg sha256 {digest} does not match the pinned picture")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    print(f"wrote {OUTPUT_PATH} ({len(data)} bytes, {width}x{height} JPEG)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
