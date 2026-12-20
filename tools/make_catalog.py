#!/usr/bin/env python3
"""NEXUSWAVE - writes docs/PROJECT_CATALOG.md and docs/ecosystem.lock.json from the manifests.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1]


def manifests(base: Path) -> list[dict]:
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(base.glob("NEXUSWAVE-*/nexuswave.project.json"))]


def catalog(items: list[dict]) -> str:
    rows = "".join(f"| [{m['name']}](https://github.com/JuanenRac/{m['name']}) | {m['version']} | {m['maturity']} | {m['role']} |\n" for m in items)
    return "# Project catalog\n\n| Repository | Version | Maturity | Role |\n|---|---|---|---|\n" + rows


def main() -> int:
    items = manifests(DOCS.parent)
    if not items:
        print("no repositories found")
        return 1
    (DOCS / "docs" / "PROJECT_CATALOG.md").write_bytes(catalog(items).encode("utf-8"))
    lock = {m["name"]: m["version"] for m in items}
    (DOCS / "docs" / "ecosystem.lock.json").write_bytes((json.dumps(lock, indent=2) + "\n").encode("utf-8"))
    print(f"catalog of {len(items)} repositories written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
