#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261206.

Writes the front page for Sunday 6 December 2026 (entry.png, drawn
fresh in this session) to the output directory. Python 3.13 standard
library only, no network, fully deterministic: the same bytes are
written on every run.

The output path is $MAKEFUN_OUTPUT_DIR/entry.png when that variable
is set, otherwise /output/entry.png.
"""
import os
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE = os.path.join(HERE, "entry.png")
BYTE_LIMIT = 1048576
SIDE_LIMIT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    raise SystemExit("main.py: " + message)


def read_image():
    try:
        with open(IMAGE, "rb") as handle:
            return handle.read()
    except OSError as exc:
        fail("cannot read entry.png: %s" % exc)


def check_whole_png(data):
    """Confirm the file is one whole PNG within the gate limits."""
    if len(data) > BYTE_LIMIT:
        fail("entry.png is %d bytes, over the 1 MiB limit" % len(data))
    if data[:8] != PNG_MAGIC:
        fail("entry.png does not start with the PNG signature")
    if len(data) < 8 + 25 or data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > SIDE_LIMIT or height > SIDE_LIMIT:
        fail("entry.png is %dx%d, over 1024x1024" % (width, height))
    offset = 8
    finished = False
    while offset + 12 <= len(data):
        (size,) = struct.unpack(">I", data[offset:offset + 4])
        kind = data[offset + 4:offset + 8]
        end = offset + 12 + size
        if end > len(data):
            fail("entry.png ends inside chunk %r" % kind)
        body = data[offset + 8:offset + 8 + size]
        (stored,) = struct.unpack(">I", data[offset + 8 + size:end])
        actual = zlib.crc32(kind)
        actual = zlib.crc32(body, actual)
        if stored != (actual & 0xFFFFFFFF):
            fail("entry.png chunk %r fails its CRC" % kind)
        offset = end
        if kind == b"IEND":
            finished = True
            break
    if not finished:
        fail("entry.png has no IEND chunk")
    if offset != len(data):
        fail("entry.png has %d trailing bytes after IEND" % (len(data) - offset))
    return width, height


def main():
    data = read_image()
    width, height = check_whole_png(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(target, "wb") as handle:
        handle.write(data)
    # Read the output back and confirm it is byte for byte the image
    # we validated: a partial or corrupted write must fail loudly
    # instead of handing the grader a broken file.
    with open(target, "rb") as handle:
        written = handle.read()
    if written != data:
        fail("wrote %s but the bytes on disk differ from entry.png" % target)
    print("wrote %s (%d bytes, %dx%d)" % (target, len(data), width, height))
    return 0


if __name__ == "__main__":
    sys.exit(main())
