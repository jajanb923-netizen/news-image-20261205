#!/usr/bin/env python3
"""news-image-20261205 entry: place the front-page picture at the output.

The image was drawn ahead of time from the verified world news of
Saturday 5 December 2026 (see work/draw.py beside the repository).
This program's whole job is to copy entry.png into the output
directory and to refuse success unless the copy passes the gate's
shape rules: a real PNG, no larger than 1 MiB, no side over 1024 px,
and byte for byte the file that shipped in the repository.
Standard library only, no network, fully deterministic.
"""

import binascii
import hashlib
import os
import struct
import sys

IMAGE = "entry.png"
BYTE_CAP = 1024 * 1024
SIDE_CAP = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_source():
    root = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(root, IMAGE), "rb") as handle:
        return handle.read()


def check_shape(blob):
    if not blob:
        raise ValueError("entry.png is empty")
    if len(blob) > BYTE_CAP:
        raise ValueError("entry.png is over the 1 MiB cap")
    if blob[:8] != PNG_MAGIC:
        raise ValueError("entry.png does not start with the PNG magic")
    # IHDR is the first chunk: width and height are big-endian u32s
    # right after the 8-byte magic, the chunk length and its type.
    width, height = struct.unpack(">II", blob[16:24])
    if width > SIDE_CAP or height > SIDE_CAP:
        raise ValueError("entry.png has a side over 1024 pixels")
    if not blob.endswith(b"IEND\xaeB`\x82"):
        raise ValueError("entry.png is missing its IEND trailer")
    check_chunks(blob)
    return width, height


def check_chunks(blob):
    """Walk every PNG chunk and verify its CRC, as the gate does."""
    pos = len(PNG_MAGIC)
    seen_iend = False
    while pos < len(blob):
        if pos + 8 > len(blob):
            raise ValueError("entry.png ends inside a chunk header")
        length = struct.unpack(">I", blob[pos:pos + 4])[0]
        kind = blob[pos + 4:pos + 8]
        end = pos + 8 + length
        if end + 4 > len(blob):
            raise ValueError("entry.png ends inside a chunk body")
        stored = struct.unpack(">I", blob[end:end + 4])[0]
        actual = binascii.crc32(blob[pos + 4:end]) & 0xFFFFFFFF
        if stored != actual:
            raise ValueError(f"entry.png chunk {kind!r} has a bad CRC")
        if kind == b"IEND":
            seen_iend = True
        pos = end + 4
    if not seen_iend or pos != len(blob):
        raise ValueError("entry.png chunks do not tile the file exactly")


def write_output(blob):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    dest = os.path.join(folder, IMAGE)
    with open(dest, "wb") as handle:
        handle.write(blob)
    with open(dest, "rb") as handle:
        written = handle.read()
    if hashlib.sha256(written).digest() != hashlib.sha256(blob).digest():
        raise ValueError("the written copy differs from the source")
    return dest


def run():
    try:
        blob = read_source()
        width, height = check_shape(blob)
        dest = write_output(blob)
    except (OSError, ValueError, struct.error) as problem:
        print("entry failed:", problem, file=sys.stderr)
        return 2
    digest = hashlib.sha256(blob).hexdigest()
    print(f"wrote {dest}: {width}x{height}, {len(blob)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
