#!/usr/bin/env python3
"""NEXUSWAVE - builds the banners and icons of every repository from the logo in brand/.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.

The banners reuse the parts of the logo as they are: the DT monogram (nx-mark), the lettering (nx-wordmark) and
the waves (nx-waves). The ecosystem banner is the logo itself.
"""
from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

DOCS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DOCS / "tools"))

from readme_src import meta, text_a, text_b, text_c  # noqa: E402

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)
TEXT = {**text_a.TEXT, **text_b.TEXT, **text_c.TEXT}
LOGO = DOCS / "brand" / "NEXUSWAVE_LOGO.svg"
FONT = "'Montserrat','Segoe UI',Roboto,Arial,sans-serif"


def parts() -> dict[str, str]:
    """The reusable pieces of the logo, as text."""
    root = ET.parse(LOGO).getroot()
    found = {"defs": ET.tostring(root.find(f"{{{SVG_NS}}}defs"), encoding="unicode")}
    for element in root.iter():
        if element.get("id") in {"nx-waves", "nx-mark", "nx-wordmark"}:
            found[element.get("id")] = ET.tostring(element, encoding="unicode")
    missing = {"nx-waves", "nx-mark", "nx-wordmark"} - set(found)
    if missing:
        raise SystemExit(f"the logo lacks {sorted(missing)}")
    return found


def banner(key: str, logo: dict[str, str]) -> str:
    name = meta.name_of(key)
    subtitle = key.replace("-", " ")
    tagline = TEXT[key][0][0]
    size = 46 if len(subtitle) <= 18 else 38
    return f"""<svg xmlns="{SVG_NS}" viewBox="0 0 1280 480" width="1280" height="480" role="img">
<title>{name}</title>
<desc>{escape(tagline)}</desc>
{logo["defs"]}
<rect width="1280" height="480" fill="url(#bgRadial)"/>
<g transform="translate(0,-215)" opacity="0.8">{logo["nx-waves"]}</g>
<g transform="translate(250.2,9.3) scale(0.58)">{logo["nx-mark"]}</g>
<g transform="translate(154.8,-86) scale(0.78)">{logo["nx-wordmark"]}</g>
<rect x="240" y="299" width="280" height="2" fill="url(#subLineLeft)"/>
<rect x="760" y="299" width="280" height="2" fill="url(#subLineRight)"/>
<circle cx="640" cy="300" r="4" fill="#38BDF8"/>
<text x="640" y="358" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="{size}" letter-spacing="8" fill="#E2E8F0">{subtitle}</text>
<text x="640" y="402" text-anchor="middle" font-family="{FONT}" font-weight="500" font-size="22" fill="#BAE6FD">{escape(tagline)}</text>
<text x="640" y="450" text-anchor="middle" font-family="{FONT}" font-weight="500" font-size="16" letter-spacing="6" fill="#94A3B8">ANALOG FM BROADCAST ECOSYSTEM</text>
</svg>
"""


def icon(logo: dict[str, str]) -> str:
    return f"""<svg xmlns="{SVG_NS}" viewBox="0 0 256 256" width="256" height="256" role="img">
<title>NEXUSWAVE</title>
{logo["defs"]}
<rect width="256" height="256" rx="48" fill="url(#bgRadial)"/>
<g transform="translate(-142,62) scale(0.385)">{logo["nx-mark"]}</g>
</svg>
"""


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    ET.fromstring(content)
    path.write_bytes(content.encode("utf-8"))


def main() -> int:
    logo = parts()
    mark = icon(logo)
    write(DOCS / "brand" / "NEXUSWAVE_ICON.svg", mark)
    write(DOCS / "images" / "NEXUSWAVE_ECOSYSTEM.svg", LOGO.read_text(encoding="utf-8"))
    count = 0
    for key in meta.REPOS:
        folder = DOCS.parent / meta.name_of(key)
        if not folder.is_dir():
            continue
        write(folder / "images" / "NEXUSWAVE_BANNER.svg", banner(key, logo))
        write(folder / "images" / "NEXUSWAVE_ICON.svg", mark)
        if key == "STUDIO":
            write(folder / "public" / "icon.svg", mark)
        count += 1
    print(f"banners and icons of {count} repositories written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
