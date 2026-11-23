#!/usr/bin/env python3
"""Generate original GRUB pixmap-style selection slices without Pillow."""

from __future__ import annotations

import binascii
import struct
import sys
import zlib
from pathlib import Path


FILL = (156, 215, 210, 38)
BORDER = (168, 202, 230, 116)
ACCENT = (156, 215, 210, 235)


def chunk(kind: bytes, payload: bytes) -> bytes:
    return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", binascii.crc32(kind + payload) & 0xFFFFFFFF)


def write_png(path: Path, width: int, height: int, edge: str) -> None:
    rows = bytearray()
    for y in range(height):
        rows.append(0)
        for x in range(width):
            pixel = FILL
            if y in (0, height - 1):
                pixel = BORDER
            if edge == "west" and x == 0:
                pixel = ACCENT
            elif edge == "east" and x == width - 1:
                pixel = BORDER
            rows.extend(pixel)

    data = b"\x89PNG\r\n\x1a\n"
    data += chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
    data += chunk(b"IDAT", zlib.compress(bytes(rows), 9))
    data += chunk(b"IEND", b"")
    path.write_bytes(data)


def main() -> int:
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    output.mkdir(parents=True, exist_ok=True)
    write_png(output / "selected_w.png", 8, 64, "west")
    write_png(output / "selected_c.png", 1, 64, "center")
    write_png(output / "selected_e.png", 8, 64, "east")
    print(f"Generated GRUB selection assets in {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
