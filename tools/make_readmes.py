#!/usr/bin/env python3
"""NEXUSWAVE - writes the eight READMEs of every repository from the texts in readme_src.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D). GPL-3.0-or-later.

    python tools/make_readmes.py                 write the READMEs of every sibling repository
    python tools/make_readmes.py --repo SERVER   only one
    python tools/make_readmes.py --check         only say which differ
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DOCS / "tools"))

from readme_src import common, meta, text_a, text_b, text_c  # noqa: E402

TEXT = {**text_a.TEXT, **text_b.TEXT, **text_c.TEXT}
GITHUB = "https://github.com/JuanenRac/"


def related(key: str) -> list[str]:
    """Repositories of the same family, plus the contract and documentation ones."""
    family = meta.REPOS[key]["family"]
    keys = [k for k, r in meta.REPOS.items() if r["family"] == family and k != key]
    return keys + [k for k in ("DOCS", "CORE", "API") if k != key and k not in keys]


def render(key: str, index: int) -> str:
    repo, data = meta.name_of(key), meta.REPOS[key]
    tagline, overview, *points = TEXT[key][index]
    suffix = common.SUFFIXES[index]
    updater = key == "UPDATER"
    written = key in common.HONESTY_BY_REPO
    title = lambda name: common.UPDATER_SCOPE[index] if written and name == "scope" else common.TITLES[name][index]
    license_name = "CERN-OHL-S-2.0" if key == "HARDWARE" else "GPL-3.0-or-later"
    links = " |\n  ".join(
        f"<b>{name}</b>" if other == suffix else f'<a href="README{other}.md">{name}</a>'
        for other, name in zip(common.SUFFIXES, common.LANGUAGE_NAMES))
    badges = "\n".join(
        f'  <img src="https://img.shields.io/badge/{label}-{value.replace("-", "--").replace(" ", "%20")}-{colour}.svg" alt="{label}">'
        for label, value, colour in (("License", license_name, "0284c7"), ("Version", meta.VERSION, "1d4ed8"), ("Maturity", "scaffolding", "94a3b8")))
    status = "\n".join(f"| {areas[index]} | {light} | {meaning[index]} |" for light, areas, meaning in common.STATUS_BY_REPO.get(key, common.STATUS_ROWS))
    head = common.STATUS_HEAD[index]
    extra = f"\n\n{common.BRAND_NOTE[index]}\n\n<p align=\"center\">\n  <img src=\"images/NEXUSWAVE_ECOSYSTEM.svg\" alt=\"NEXUSWAVE\" width=\"100%\">\n</p>" if key == "DOCS" else ""
    scope = "\n".join(f"- {point}" for point in points)
    rules = "\n".join(f"- {rule}" for rule in common.RULES[index])
    others = " · ".join(f"[{meta.name_of(k)}]({GITHUB}{meta.name_of(k)})" for k in related(key))
    modules = ", ".join(data["modules"])
    honesty = common.HONESTY_BY_REPO.get(key, common.HONESTY)[index]
    commands = ("python -m pip install -e \".[dev]\"\npython -m pytest tests -q\npython -m nexuswave_updater --cli status" if updater
                else "python tools/nexuswave_project_tool.py build-test .")
    return f"""<p align="center">
  <img src="images/NEXUSWAVE_BANNER.svg" alt="{repo} banner" width="100%">
</p>

# {repo}

<p align="center">
  {links}
</p>

### {tagline}

<p align="center">
{badges}
</p>

---

{honesty}

## {title("overview")}

{common.PLATFORM[index]}

{overview}{extra}

## {title("status")}

{common.LEGEND[index]}

| {head[0]} | {head[1]} | {head[2]} |
|---|---|---|
{status}

## {title("scope")}

{scope}

## {title("architecture")}

<p align="center">
  <img src="images/architecture.svg" alt="{repo} - {title("architecture")}" width="100%">
</p>

{common.MODULES_LABEL[index]}: {modules}.

## {title("structure")}

<p align="center">
  <img src="images/repository-structure.svg" alt="{repo} - {title("structure")}" width="100%">
</p>

## {title("start")}

{common.START_TEXT[index]}

```bash
git clone {GITHUB}{repo}.git
cd {repo}
python tools/nexuswave_ci_validate.py
{commands}
```

## {title("rules")}

{rules}

## {title("related")}

{others}

## {title("license")}

{common.LICENSE_TEXT[index].format(license=license_name)}
"""


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", help="name without the NEXUSWAVE- prefix")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    stale = 0
    for key in ([args.repo] if args.repo else meta.REPOS):
        folder = DOCS.parent / meta.name_of(key)
        if not folder.is_dir():
            continue
        for index, suffix in enumerate(common.SUFFIXES):
            path = folder / f"README{suffix}.md"
            data = render(key, index).encode("utf-8")
            current = path.read_bytes() if path.is_file() else b""
            if current.replace(b"\r\n", b"\n") == data:
                continue
            stale += 1
            if args.check:
                print(f"STALE {folder.name}/{path.name}")
            else:
                path.write_bytes(data)
    print(f"{stale} README(s) {'differ' if args.check else 'written'}")
    return 1 if args.check and stale else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
