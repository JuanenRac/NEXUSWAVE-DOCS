#!/usr/bin/env python3
"""NEXUSWAVE - builds the banners and icons of every repository from the logo in brand/.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.

The banners reuse the parts of the logo as they are: the DT monogram (nx-mark), the lettering (nx-wordmark) and
the waves (nx-waves). The ecosystem banner is the logo itself.
"""
from __future__ import annotations

import json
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


BLACK, SURFACE, LINE, SILVER, LIGHT, WHITE = "#020817", "#0A1A38", "#4C6386", "#94A3B8", "#E2E8F0", "#FFFFFF"
BLUE, BLUE_BRIGHT, BLUE_DEEP = "#0284C7", "#38BDF8", "#1D4ED8"
SANS = "'Montserrat','Segoe UI',Roboto,Arial,sans-serif"
BANNER_DEFS = f"""<defs>
  <linearGradient id="nxb-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{SURFACE}"/><stop offset="0.55" stop-color="{BLACK}"/><stop offset="1" stop-color="{BLACK}"/></linearGradient>
  <radialGradient id="nxb-glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{BLUE}" stop-opacity="0.45"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
  <linearGradient id="nxb-silver" x1="0" y1="0" x2="0.2" y2="1"><stop offset="0" stop-color="{WHITE}"/><stop offset="0.35" stop-color="#EBEFF3"/><stop offset="0.65" stop-color="#B2BAC2"/><stop offset="0.85" stop-color="#F5F7F9"/><stop offset="1" stop-color="#8F98A3"/></linearGradient>
  <linearGradient id="nxb-line" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{BLUE_DEEP}" stop-opacity="0.15"/><stop offset="0.5" stop-color="{BLUE_BRIGHT}"/><stop offset="1" stop-color="{BLUE_DEEP}" stop-opacity="0.15"/></linearGradient>
  <pattern id="nxb-dots" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="4.5" cy="4.5" r="1" fill="{BLUE}" fill-opacity="0.16"/></pattern>
</defs>"""


def maturity_of(key: str) -> str:
    """The maturity in the manifest of the repository; scaffolding when it is not next to this one."""
    manifest = DOCS.parent / meta.name_of(key) / "nexuswave.project.json"
    return json.loads(manifest.read_text(encoding="utf-8"))["maturity"] if manifest.is_file() else "scaffolding"


def banner(key: str, logo: dict[str, str]) -> str:
    name, data = meta.name_of(key), meta.REPOS[key]
    label = f"NEXUSWAVE \u00b7 {key.replace('-', ' ')}"
    size = min(52, int((766 / len(name) - 3) / 0.7))
    pills, x = [], 0
    for index, item in enumerate(data["technologies"][:4]):
        word = item.upper()
        width = int(len(word) * 6.8) + 36
        colour = BLUE_BRIGHT if index % 2 == 0 else LIGHT
        pills.append(f'<rect x="{x}" y="0" width="{width}" height="22" rx="11" fill="{SURFACE}" stroke="{LINE}"/>'
                     f'<circle cx="{x + 12}" cy="11" r="4" fill="{colour}"/>'
                     f'<text x="{x + 23}" y="15" font-family="{SANS}" font-weight="600" font-size="10" fill="{LIGHT}">{escape(word)}</text>')
        x += width + 10
    step = 200
    wave = "M0 270" + "".join(f" q {step / 4:g} -9 {step / 2:g} 0 t {step / 2:g} 0" for _ in range(6))
    return f"""<svg xmlns="{SVG_NS}" viewBox="0 0 1200 300" width="100%" height="100%" role="img">
<title>{name}</title>
<desc>{escape(TEXT[key][0][0])}</desc>
{logo["defs"]}
{BANNER_DEFS}
<rect width="1200" height="300" fill="url(#nxb-bg)"/>
<rect width="1200" height="300" fill="url(#nxb-dots)"/>
<ellipse cx="190" cy="150" rx="200" ry="135" fill="url(#nxb-glow)"/>
<rect x="10" y="10" width="1180" height="280" rx="6" fill="none" stroke="{LINE}" stroke-opacity="0.7"/>
<path d="M10 36V10H36 M1164 10H1190V36 M10 264V290H36 M1164 290H1190V264" fill="none" stroke="{BLUE_BRIGHT}" stroke-width="3"/>
<path d="{wave}" fill="none" stroke="url(#nxb-line)" stroke-width="1.6" stroke-dasharray="120 14"><animate attributeName="stroke-dashoffset" values="268;0" dur="6s" repeatCount="indefinite"/></path>
<g transform="translate(-146,60) scale(0.489)">{logo["nx-mark"]}</g>
<line x1="366" y1="56" x2="366" y2="244" stroke="{BLUE}" stroke-width="2" opacity="0.85"/>
<g transform="translate(394 0)">
  <rect x="0" y="62" width="{int(len(label) * 9.9) + 28}" height="24" rx="4" fill="{BLUE}" fill-opacity="0.18" stroke="{BLUE}"/>
  <text x="12" y="78" font-family="{SANS}" font-weight="700" font-size="11" fill="{WHITE}" letter-spacing="2.4">{escape(label)}</text>
  <text x="0" y="146" font-family="{SANS}" font-weight="800" font-size="{size}" fill="url(#nxb-silver)" letter-spacing="3">{name}</text>
  <text x="0" y="182" font-family="{SANS}" font-weight="700" font-size="20" fill="{BLUE_BRIGHT}" letter-spacing="4">{escape(data["family"].upper())}</text>
  <text x="0" y="210" font-family="{SANS}" font-weight="500" font-size="12" fill="{SILVER}" letter-spacing="1.5">{escape("  /  ".join(t.upper() for t in data["technologies"]))}</text>
  <g transform="translate(0 226)">{"".join(pills)}</g>
</g>
<g transform="translate(1030 30)"><rect x="0" y="0" width="140" height="24" rx="12" fill="{BLACK}" stroke="{LINE}"/><circle cx="16" cy="12" r="4" fill="{BLUE_BRIGHT}"><animate attributeName="opacity" values="0.3;1;0.3" dur="1.6s" repeatCount="indefinite"/></circle><text x="29" y="16" font-family="monospace" font-weight="700" font-size="11" fill="{LIGHT}">{maturity_of(key).upper()}</text></g>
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
