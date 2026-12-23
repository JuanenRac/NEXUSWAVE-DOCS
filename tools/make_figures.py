#!/usr/bin/env python3
"""NEXUSWAVE - draws images/architecture.svg (from docs/architecture.json) and images/repository-structure.svg.

--repo NAME draws one repository; --check writes nothing and fails when a figure is out of date.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

DOCS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DOCS / "tools"))

from readme_src import meta  # noqa: E402

FONT = "'Segoe UI',Roboto,Arial,sans-serif"
HIDDEN = {".git", ".build", ".swiftpm", "DerivedData", "Generated", "build", "node_modules", "__pycache__", "dist", ".gradle"}
ABOUT = {
    "App": "Screens of the iPhone app", "Sources": "Source code", "Tests": "Automated tests", "Package.swift": "Swift package",
    "project.yml": "Xcode project (XcodeGen)",
    ".github": "Workflows, issue forms, pull request template", "app": "Android application", "asyncapi": "Event contract (WebSocket, MQTT)",
    "brand": "Logo and icon of the ecosystem", "CAD": "Mechanical design", "components": "Firmware components", "conformance": "Accepted and rejected examples",
    "core": "Hardware-independent C++ core", "config": "Configuration files", "data": "Runtime data (not committed)", "docs": "Notes and design records", "e2e": "End-to-end tests",
    "EDA": "Electronic design", "examples": "Examples", "firmware_base": "Shared firmware base", "gradle": "Gradle wrapper", "images": "Banner, icon and figures",
    "main": "ESP-IDF firmware entry", "nginx": "Web server settings", "openapi": "HTTP contract", "panel": "Web panel of the node", "public": "Static web files",
    "python": "Python client", "reference": "Python reference model", "schemas": "JSON schemas", "secrets": "Local secrets (not committed)",
    "simulator": "PC simulator", "src": "Source code", "tests": "Automated tests", "tools": "Validation and build tools", "variants": "Board variants",
    "vectors": "Test vectors", "wear": "Wear OS application",
    "nexuswave.project.json": "Project manifest (version, role, maturity)", "CHANGELOG.md": "Changes by version", "LICENSE": "Licence",
    "CMakeLists.txt": "CMake entry", "package.json": "Node.js package", "pyproject.toml": "Python package", "Dockerfile": "Container image",
    "build.gradle.kts": "Gradle build", "firmware_base.lock": "Pinned copy of the firmware base", "partitions.csv": "Flash partitions",
    "README.md": "This document, in eight languages",
    "run-gui.vbs": "Windows launcher of the window",
}


def esc_fit(label: str, width: float, size: float) -> tuple[str, float]:
    return escape(label), round(min(size, width / (max(len(label), 1) * 0.6)), 1)


def text(x: float, y: float, label: str, width: float, size: float, colour: str, weight: int = 500, anchor: str = "middle") -> str:
    body, fitted = esc_fit(label, width, size)
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-size="{fitted}" font-weight="{weight}" fill="{colour}">{body}</text>'


def frame(width: int, height: int, title: str, body: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img">\n'
            f"<title>{escape(title)}</title>\n"
            "<style>.flow{stroke-dasharray:6 10;animation:flow 2.4s linear infinite}@keyframes flow{to{stroke-dashoffset:-32}}</style>\n"
            f'<rect width="{width}" height="{height}" rx="16" fill="#020817"/>\n{body}</svg>\n')


def architecture(data: dict) -> str:
    inputs, modules, outputs = data["inputs"], data["modules"], data["outputs"]
    height = 130 + max(len(modules) * 56, len(inputs) * 76, len(outputs) * 76, 150)
    middle = 80 + (height - 100) / 2
    body = [text(190, 44, "RECEIVES", 300, 15, "#94A3B8", 700), text(1010, 44, "DELIVERS", 300, 15, "#94A3B8", 700)]
    body.append(f'<rect x="410" y="24" width="380" height="{height - 48}" rx="14" fill="#05132E" stroke="#38BDF8" stroke-width="2"/>')
    body.append(text(600, 58, data["repository"], 350, 20, "#F8FAFC", 700))
    top = middle - len(modules) * 56 / 2 + 8
    for i, name in enumerate(modules):
        y = top + i * 56
        body.append(f'<rect x="440" y="{y}" width="320" height="42" rx="8" fill="#0A2A5E"/>')
        body.append(text(600, y + 27, name, 300, 16, "#E2E8F0"))
    for items, x, start, end, bend in ((inputs, 40, 340, 410, 1), (outputs, 860, 790, 860, -1)):
        first = middle - len(items) * 76 / 2 + 10
        for i, name in enumerate(items):
            y = first + i * 76
            centre = y + 28
            body.append(f'<rect x="{x}" y="{y}" width="300" height="56" rx="10" fill="#05132E" stroke="#94A3B8"/>')
            body.append(text(x + 150, y + 34, name, 278, 16, "#F8FAFC"))
            a, b = (centre, middle) if bend == 1 else (middle, centre)
            body.append(f'<path class="flow" d="M {start} {a} C {start + 35} {a}, {end - 35} {b}, {end} {b}" fill="none" stroke="#38BDF8" stroke-width="2"/>')
    return frame(1200, int(height), f"{data['repository']} architecture", "\n".join(body) + "\n")


def tracked(folder: Path) -> set[str] | None:
    """Top-level names that git would publish (local caches and ignored files are not), or None outside a repository."""
    if not (folder / ".git").exists():
        return None
    listed = subprocess.run(["git", "-C", str(folder), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                            capture_output=True, check=True, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    return {path.split("/")[0] for path in listed.stdout.decode("utf-8").split("\0") if path}


def entries(folder: Path) -> list[tuple[str, str]]:
    names = tracked(folder)
    found = [p for p in folder.iterdir()
             if p.name not in HIDDEN and not p.name.endswith(".egg-info") and (names is None or p.name in names)]
    directories = sorted((p for p in found if p.is_dir()), key=lambda p: p.name.lower())
    rows = [(f"{p.name}/", ABOUT.get(p.name, "Project files")) for p in directories]
    rows += [(name, ABOUT[name]) for name in ABOUT if (folder / name).is_file() and (names is None or name in names)]
    return rows


def structure(folder: Path) -> str:
    rows = entries(folder)
    half = (len(rows) + 1) // 2
    height = 90 + half * 46
    body = [text(40, 46, f"{folder.name}/", 900, 20, "#38BDF8", 700, "start")]
    for i, (name, about) in enumerate(rows):
        column, line = divmod(i, half)
        x, y = 40 + column * 580, 70 + line * 46
        body.append(f'<rect x="{x}" y="{y}" width="540" height="38" rx="8" fill="#05132E"/>')
        body.append(f'<rect x="{x}" y="{y}" width="4" height="38" rx="2" fill="{"#38BDF8" if name.endswith("/") else "#94A3B8"}"/>')
        body.append(text(x + 18, y + 24, name, 200, 15, "#F8FAFC", 600, "start"))
        body.append(text(x + 240, y + 24, about, 288, 13, "#94A3B8", 400, "start"))
    return frame(1200, height, f"{folder.name} repository structure", "\n".join(body) + "\n")


def figures(folder: Path, data: dict) -> dict[str, str]:
    return {"architecture.svg": architecture(data), "repository-structure.svg": structure(folder)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", help="name without the NEXUSWAVE- prefix")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    if args.repo and args.repo not in meta.REPOS:
        parser.error(f"unknown repository: {args.repo}")
    count = stale = 0
    for key in ([args.repo] if args.repo else meta.REPOS):
        folder = DOCS.parent / meta.name_of(key)
        source = folder / "docs" / "architecture.json"
        if not source.is_file():
            continue
        for name, content in figures(folder, json.loads(source.read_text(encoding="utf-8"))).items():
            ET.fromstring(content)
            path = folder / "images" / name
            if args.check:
                if not path.is_file() or path.read_bytes().replace(b"\r\n", b"\n") != content.encode("utf-8"):
                    print(f"STALE {folder.name}/images/{name}")
                    stale += 1
                continue
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(content.encode("utf-8"))
        count += 1
    print(f"figures of {count} repositories {'checked' if args.check else 'written'}")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
