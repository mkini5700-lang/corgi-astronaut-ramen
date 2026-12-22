#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Emit the corgi astronaut ramen entry image.

Reads entry.png beside this file, validates it (PNG signature, IHDR
1024x1024 with a correct CRC, at most 1 MiB), and copies it atomically
to $OUTPUT_DIR/entry.png (falling back to $MAKEFUN_OUTPUT_DIR, then
/output) with mode 0644. The bytes written are read back and compared
before exiting, so a truncated or corrupted copy fails loudly instead
of passing silently.
"""

import binascii
import hashlib
import os
import struct
import sys
import tempfile
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
# Legal PNG (bit depth, color type) pairs.
LEGAL_DEPTHS = {
    0: {1, 2, 4, 8, 16},  # grayscale
    2: {8, 16},  # truecolor
    3: {1, 2, 4, 8},  # indexed
    4: {8, 16},  # grayscale + alpha
    6: {8, 16},  # truecolor + alpha
}


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def validate(data):
    if len(data) == 0:
        raise ValueError("entry.png is empty")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    # First chunk must be IHDR: 4-byte length, 4-byte type, 13 bytes of
    # data (width, height, bit depth, color type, compression, filter,
    # interlace), then a 4-byte CRC over type + data.
    if len(data) < 8 + 4 + 4 + 13 + 4:
        raise ValueError("entry.png is too short to contain a full IHDR chunk")
    ihdr_length = struct.unpack(">I", data[8:12])[0]
    if data[12:16] != b"IHDR" or ihdr_length != 13:
        raise ValueError("first PNG chunk is not a 13-byte IHDR")
    stored_crc = struct.unpack(">I", data[29:33])[0]
    if binascii.crc32(data[12:29]) & 0xFFFFFFFF != stored_crc:
        raise ValueError("IHDR CRC does not match; entry.png is corrupted")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"entry.png is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    bit_depth, color_type = data[24], data[25]
    if bit_depth not in LEGAL_DEPTHS.get(color_type, set()):
        raise ValueError(
            f"illegal PNG bit depth {bit_depth} for color type {color_type}"
        )
    if data[26] != 0 or data[27] != 0 or data[28] not in (0, 1):
        raise ValueError("IHDR compression/filter/interlace bytes are invalid")


def output_dir():
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(name, "").strip()
        if value:
            return Path(value)
    return Path("/output")


def write_atomically(dest, data):
    fd, tmp_name = tempfile.mkstemp(
        dir=dest.parent, prefix=".entry-", suffix=".png"
    )
    try:
        with os.fdopen(fd, "wb") as tmp:
            tmp.write(data)
            tmp.flush()
            os.fsync(tmp.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, dest)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    # Make the rename itself durable where the filesystem supports it.
    try:
        dir_fd = os.open(dest.parent, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except OSError:
        pass


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    try:
        data = source.read_bytes()
    except OSError as exc:
        return fail(f"cannot read {source}: {exc}")
    try:
        validate(data)
    except ValueError as exc:
        return fail(str(exc))

    dest_dir = output_dir()
    dest = dest_dir / "entry.png"
    try:
        dest_dir.mkdir(parents=True, exist_ok=True)
        if dest.resolve() != source:
            write_atomically(dest, data)
        else:
            os.chmod(dest, 0o644)
        written = dest.read_bytes()
    except OSError as exc:
        return fail(f"cannot write output: {exc}")
    if hashlib.sha256(written).digest() != hashlib.sha256(data).digest():
        return fail("output entry.png does not match the source image")
    if dest.stat().st_mode & 0o777 != 0o644:
        return fail("output entry.png does not have mode 0644")
    return 0


if __name__ == "__main__":
    sys.exit(main())
