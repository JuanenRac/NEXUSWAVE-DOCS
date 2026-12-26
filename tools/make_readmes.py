#!/usr/bin/env python3
"""NEXUSWAVE - writes the eight READMEs of every repository from the texts in readme_src.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.

    python tools/make_readmes.py                 write the READMEs of every sibling repository
    python tools/make_readmes.py --repo SERVER   only one
    python tools/make_readmes.py --check         only say which differ
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DOCS / "tools"))

from readme_src import common, maturity, meta, screenshots, tests, text_a, text_b, text_c, today  # noqa: E402

TEXT = {**text_a.TEXT, **text_b.TEXT, **text_c.TEXT}
GITHUB = "https://github.com/JuanenRac/"

# Repositories that are beyond the skeleton without being finished: a state line and rows that say so.
_PARTIAL = ("NODE-IP-MPX", "API", "SERVER", "STUDIO", "SDK", "CORE", "MONITORING", "UI", "TOOLS")
HONESTY_BY_REPO = {**common.HONESTY_BY_REPO, **{key: today.PARTIAL_HONESTY for key in _PARTIAL}}
STATUS_BY_REPO = {**common.STATUS_BY_REPO, **{key: today.partial_status_rows(common.STATUS_ROWS) for key in _PARTIAL}}
_PIECES = ("ANDROID", "IOS", "DOCS", "FIRMWARE", "HARDWARE", "HMI-LOCAL", "HMI-NETWORK", "NETWORK", "NODE-AUDIO-PROCESSOR", "NODE-MONITOR", "NODE-RDS", "NODE-TRANSMITTER-CONTROL", "TEST", "WATCH-ANDROID")
HONESTY_BY_REPO.update({key: today.PIECES_HONESTY for key in _PIECES})
STATUS_BY_REPO.update({key: today.pieces_status_rows(common.STATUS_ROWS) for key in _PIECES})
HONESTY_BY_REPO.update({key: today.SERVICE_HONESTY for key in ("SERVER", "STUDIO")})
STATUS_BY_REPO.update({key: today.service_status_rows(common.STATUS_ROWS) for key in ("SERVER", "STUDIO")})

HONESTY_BY_REPO["IOS"] = [
    '**Where it stands:** version 0.0.1. The application is written and has unit tests run on macOS and a build for the iPhone simulator. It has not been tried on an iPhone or against an installed server, and nothing has been tried on real hardware.',
    '**Dónde está:** versión 0.0.1. La aplicación está escrita y tiene pruebas unitarias en macOS y una compilación para el simulador de iPhone. No se ha probado en un iPhone ni contra un servidor instalado, y nada se ha probado en hardware real.',
    '**Stand:** Version 0.0.1. Die App ist geschrieben, hat Unit-Tests unter macOS und wird für den iPhone-Simulator gebaut. Auf einem iPhone oder gegen einen installierten Server wurde sie nicht erprobt, und auf echter Hardware wurde nichts erprobt.',
    "**Où en est le projet :** version 0.0.1. L'application est écrite, avec des tests unitaires sous macOS et une compilation pour le simulateur iPhone. Elle n'a pas été essayée sur un iPhone ni contre un serveur installé, et rien n'a été essayé sur du matériel réel.",
    "**A che punto è:** versione 0.0.1. L'app è scritta, con test unitari su macOS e una compilazione per il simulatore iPhone. Non è stata provata su un iPhone né con un server installato, e nulla è stato provato su hardware reale.",
    '**現状:** バージョン 0.0.1。アプリは実装済みで、macOS での単体テストと iPhone シミュレーター向けのビルドがあります。iPhone の実機や導入済みサーバーでは試しておらず、実際のハードウェアでは何も試していません。',
    '**当前状态：** 版本 0.0.1。应用已编写完成，在 macOS 上运行单元测试，并为 iPhone 模拟器构建。尚未在 iPhone 上或对接已安装的服务器试用，也未在任何真实硬件上试用。',
    '**Em que ponto está:** versão 0.0.1. A aplicação está escrita, com testes unitários em macOS e uma compilação para o simulador de iPhone. Não foi experimentada num iPhone nem contra um servidor instalado, e nada foi experimentado em hardware real.',
]

AUTHOR_HEAD = """<!-- =============================================================================
{name}
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
{license} - see LICENSE
============================================================================= -->

"""


FAMILY_INTRO = {'': '**NEXUSWAVE** is made of independent repositories. Each one has its own version, its own tests and its own README; this is the whole family:', '_spa': '**NEXUSWAVE** está formado por repositorios independientes. Cada uno tiene su versión, sus pruebas y su README; esta es la familia completa:', '_deu': '**NEXUSWAVE** besteht aus unabhängigen Repositorys. Jedes hat seine eigene Version, eigene Tests und ein eigenes README; das ist die ganze Familie:', '_fra': '**NEXUSWAVE** est composé de dépôts indépendants. Chacun a sa version, ses tests et son README ; voici toute la famille :', '_ita': "**NEXUSWAVE** è formato da repository indipendenti. Ognuno ha la sua versione, i suoi test e il suo README; questa è l'intera famiglia:", '_jpn': '**NEXUSWAVE** は独立したリポジトリで構成されています。それぞれに固有のバージョン、テスト、README があります。全体は次のとおりです。', '_zho': '**NEXUSWAVE** 由相互独立的仓库组成。每个仓库有自己的版本、测试和 README，完整列表如下：', '_por': '**NEXUSWAVE** é composto por repositórios independentes. Cada um tem a sua versão, os seus testes e o seu README; esta é a família completa:'}
THIS_REPO = {'': 'this repository', '_spa': 'este repositorio', '_deu': 'dieses Repository', '_fra': 'ce dépôt', '_ita': 'questo repository', '_jpn': 'このリポジトリ', '_zho': '本仓库', '_por': 'este repositório'}
AUTHOR = {"": "Author", "_spa": "Autor", "_deu": "Autor", "_fra": "Auteur", "_ita": "Autore", "_jpn": "作者", "_zho": "作者", "_por": "Autor"}


def manifest_of(key: str) -> dict:
    """The manifest of the repository (the skeleton values when it is not next to this one)."""
    manifest = DOCS.parent / meta.name_of(key) / "nexuswave.project.json"
    if manifest.is_file():
        return json.loads(manifest.read_text(encoding="utf-8"))
    return {"version": meta.VERSION, "maturity": "scaffolding", "evidence": "none"}


def version_of(key: str) -> str:
    """The version in the manifest of the repository."""
    return manifest_of(key)["version"]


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
        for label, value, colour in (("License", license_name, "0284c7"), ("Version", version_of(key), "1d4ed8"), ("Maturity", manifest_of(key)["maturity"], "94a3b8")))
    on_hardware = manifest_of(key)["evidence"] in maturity.ON_HARDWARE
    rows = STATUS_BY_REPO.get(key, common.STATUS_ROWS)
    if on_hardware:  # only the hardware row changes
        rows = [("🟠", areas, maturity.BENCH_HARDWARE[key]) if areas[0] == "Hardware" else (light, areas, meaning) for light, areas, meaning in rows]
    status = "\n".join(f"| {areas[index]} | {light} | {meaning[index]} |" for light, areas, meaning in rows)
    head = common.STATUS_HEAD[index]
    extra = f"\n\n{common.BRAND_NOTE[index]}\n\n<p align=\"center\">\n  <img src=\"images/NEXUSWAVE_ECOSYSTEM.svg\" alt=\"NEXUSWAVE\" width=\"100%\">\n</p>" if key == "DOCS" else ""
    today_text = f" {today.EXTRA_TODAY[key][index]}" if key in today.EXTRA_TODAY else ""
    scope = "\n".join(f"- {point}" for point in points)
    family_rules = common.RULES[index]
    if on_hardware:
        family_rules = [maturity.BENCH_RULE[index], *family_rules[1:]]
    rules = "\n".join(f"- {rule}" for rule in family_rules)
    family = "\n".join(
        (f"* **{meta.name_of(k)}** ({THIS_REPO[suffix]})" if k == key else f"* **[{meta.name_of(k)}]({GITHUB}{meta.name_of(k)})**")
        + f" - {TEXT[k][index][0]}" for k in meta.REPOS)
    others = FAMILY_INTRO[suffix] + "\n\n" + family
    modules = ", ".join(data["modules"])
    facts = f"\n\n| | |\n|---|---|\n| {tests.LABEL[index]} | {tests.TESTS[key][0]} ({tests.TESTS[key][1]}) |" if key in tests.TESTS else ""
    words = maturity.BENCH_HONESTY[key] if on_hardware else HONESTY_BY_REPO.get(key, common.HONESTY)
    honesty = words[index].replace(meta.VERSION, version_of(key))
    commands = ("python -m pip install -e \".[dev]\"\npython -m pytest tests -q\npython -m nexuswave_updater --cli status" if updater
                else "swift test\n# On a Mac, to open the app in Xcode:\nbrew install xcodegen && xcodegen generate" if key == "IOS"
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

{honesty}{facts}

## {title("overview")}

{common.PLATFORM[index]}

{overview}{today_text}{extra}{screenshots.section(key, index)}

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

## 👤 {AUTHOR[suffix]}

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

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
            head = AUTHOR_HEAD.format(name=meta.name_of(key), license="CERN-OHL-S-2.0" if key == "HARDWARE" else "GPL-3.0-or-later")
            data = (head + render(key, index)).encode("utf-8")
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
