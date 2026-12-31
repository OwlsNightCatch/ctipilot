"""The icon files of the site, drawn from the mark in the header.

Arcs and a dot in `logo.favicon_fg` on a rounded square in `logo.favicon_bg`
(config/branding.yaml), as SVG and as PNG with the standard library alone. A
file in `logo.favicon` or a text in `logo.favicon_text` wins, which
`site/build.py` decides.
"""

from __future__ import annotations

import json
import math
import re
import struct
import zlib

PNG_SIZES = {"apple-touch-icon.png": 180, "icon-192.png": 192, "icon-512.png": 512}
ICO_SIZES = (16, 32, 48)
# The mark on a grid of 24: two half circles and a dot, moved down so that it
# sits in the middle of the square.
_CENTER = (12.0, 14.6)
_STROKE = 2.0
_ARCS = (8.5, 4.5)
_DOT = 2.0
_CORNER = 5.0


def rgb(color: str) -> tuple[int, int, int] | None:
    """`#e85d75` or `#e57` as three numbers, None for any other CSS color."""
    c = color.strip().lstrip("#")
    c = "".join(x * 2 for x in c) if len(c) == 3 else c
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) if re.fullmatch(r"[0-9a-fA-F]{6}", c) else None  # type: ignore[return-value]


def svg(bg: str, fg: str) -> str:
    """The icon as an SVG file."""
    x, y = _CENTER
    arcs = "".join(f"M{x - r:g} {y:g}a{r:g} {r:g} 0 0 1 {2 * r:g} 0" for r in _ARCS)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="24" height="24" rx="{_CORNER:g}" fill="{bg}"/>'
            f'<path d="{arcs}" stroke="{fg}" stroke-width="{_STROKE:g}" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{x:g}" cy="{y:g}" r="{_DOT:g}" fill="{fg}"/></svg>\n')


def _distance_to_mark(px: float, py: float) -> float:
    """How far a point lies outside the mark, negative inside it."""
    x, y = px - _CENTER[0], py - _CENTER[1]
    d = math.hypot(x, y) - _DOT
    for r in _ARCS:
        arc = abs(math.hypot(x, y) - r) if y <= 0 else math.hypot(abs(x) - r, y)
        d = min(d, arc - _STROKE / 2)
    return d


def _distance_to_square(px: float, py: float) -> float:
    qx, qy = abs(px - 12) - (12 - _CORNER), abs(py - 12) - (12 - _CORNER)
    return math.hypot(max(qx, 0), max(qy, 0)) + min(max(qx, qy), 0) - _CORNER


def png(size: int, bg: tuple[int, int, int], fg: tuple[int, int, int], *, full: bool = False) -> bytes:
    """The icon as a PNG of `size` pixels. `full` leaves the corners square,
    for a phone that cuts them itself."""
    px = size / 24
    rows = bytearray()
    for j in range(size):
        rows.append(0)
        for i in range(size):
            x, y = (i + .5) / px, (j + .5) / px
            ink = min(1.0, max(0.0, .5 - _distance_to_mark(x, y) * px))
            alpha = 1.0 if full else min(1.0, max(0.0, .5 - _distance_to_square(x, y) * px))
            rows += bytes(round(b + (f - b) * ink) for b, f in zip(bg, fg)) + bytes([round(255 * alpha)])

    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes(rows), 9)) + chunk(b"IEND", b""))


def ico(images: dict[int, bytes]) -> bytes:
    """A favicon.ico that holds the PNG of each size."""
    head, body, at = struct.pack("<HHH", 0, 1, len(images)), b"", 6 + 16 * len(images)
    for size, data in sorted(images.items()):
        head += struct.pack("<BBBBHHII", size % 256, size % 256, 0, 0, 1, 32, len(data), at + len(body))
        body += data
    return head + body


def manifest(name: str, theme: str) -> str:
    """`site.webmanifest`: the name and the two large icons."""
    return json.dumps({
        "name": name, "short_name": name, "start_url": "./", "display": "browser", "background_color": theme, "theme_color": theme,
        "icons": [{"src": f"icon-{n}.png", "sizes": f"{n}x{n}", "type": "image/png"} for n in (192, 512)]}, ensure_ascii=False) + "\n"


def files(bg: str, fg: str, *, name: str, theme: str) -> dict[str, bytes]:
    """Every icon file, by its name at the root of the site. Only the SVG and
    the manifest when a color is no hex value, which cannot be drawn here."""
    out = {"icon.svg": svg(bg, fg).encode(), "site.webmanifest": manifest(name, theme).encode()}
    b, f = rgb(bg), rgb(fg)
    if b and f:
        out["favicon.ico"] = ico({n: png(n, b, f) for n in ICO_SIZES})
        out.update({n: png(size, b, f, full=n.startswith("apple")) for n, size in PNG_SIZES.items()})
    return out
