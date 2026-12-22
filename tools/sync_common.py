#!/usr/bin/env python3
"""NEXUSWAVE - writes into every repository the files they all share.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.

    python tools/sync_common.py            write the shared files in every sibling NEXUSWAVE-* repository
    python tools/sync_common.py --check    only say which differ
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1]
BASE = DOCS.parent
TEMPLATES = DOCS / "tools" / "templates"
TOOL_COPIES = ["nexuswave_ci_validate.py", "nexuswave_project_tool.py"]
CHECKOUT = "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1"
CODEQL = "819595899d1cfe1cc8699600736abce75d59edb3 # v4"


def repositories() -> list[Path]:
    return sorted(p for p in BASE.glob("NEXUSWAVE-*") if (p / "nexuswave.project.json").is_file())


def codeql(repo: Path) -> str:
    languages = ["python", "actions"]
    if (repo / "package.json").is_file():
        languages.insert(1, "javascript-typescript")
    if (repo / "tests" / "CMakeLists.txt").is_file():
        languages.insert(1, "c-cpp")
    matrix = "\n".join(f'          - "{name}"' for name in languages)
    return f"""name: CodeQL

# Findings are warnings in the Security tab; this workflow does not gate merges.
on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: codeql-${{{{ github.ref }}}}
  cancel-in-progress: ${{{{ github.ref != 'refs/heads/main' }}}}

jobs:
  analyze:
    name: Analyze (${{{{ matrix.language }}}})
    runs-on: ubuntu-24.04
    timeout-minutes: 30
    permissions:
      contents: read
      security-events: write
    strategy:
      fail-fast: false
      matrix:
        language:
{matrix}
    steps:
      - uses: {CHECKOUT}
        with:
          persist-credentials: false
      - uses: github/codeql-action/init@{CODEQL}
        with:
          languages: ${{{{ matrix.language }}}}
          build-mode: none
      - uses: github/codeql-action/analyze@{CODEQL}
        with:
          category: "/language:${{{{ matrix.language }}}}"
"""


def dependabot(repo: Path) -> str:
    ecosystems = []
    if (repo / "package.json").is_file():
        ecosystems.append("npm")
    if (repo / "pyproject.toml").is_file():
        ecosystems.append("pip")
    if (repo / "Dockerfile").is_file():
        ecosystems.append("docker")
    if (repo / "gradlew").is_file():
        ecosystems.append("gradle")
    ecosystems.append("github-actions")
    blocks = []
    for name in ecosystems:
        blocks.append(f"""  - package-ecosystem: "{name}"
    directory: "/"
    schedule:
      interval: "weekly"
      day: "friday"
    open-pull-requests-limit: 3
    cooldown:
      default-days: 7
    labels:
      - "dependencies"
    groups:
      {name.replace('-', '_')}_updates:
        patterns:
          - "*"
""")
    return "version: 2\nupdates:\n" + "".join(blocks)

SETUP_PYTHON = "actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0"

# ---- the updater: pytest, a virtual environment of its own and no hardware -------------------------------------------------------------------------
UPDATER = "NEXUSWAVE-UPDATER"


def updater_files(checkout: str, setup_python: str) -> dict[str, str]:
    """The workflow and the launchers of the updater, which replace the ones of the other repositories."""
    head = "# NEXUSWAVE - written by the generators of NEXUSWAVE-DOCS; do not edit this copy.\n"
    files = {".github/workflows/ci.yml": head + f"""name: NEXUSWAVE updater CI

on:
  push:
  pull_request:
  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: ${{{{ github.workflow }}}}-${{{{ github.ref }}}}
  cancel-in-progress: ${{{{ github.ref != 'refs/heads/main' }}}}

jobs:
  baseline:
    name: Validate, lint and test
    runs-on: ubuntu-24.04
    timeout-minutes: 30
    steps:
      - name: Check out repository
        uses: {checkout}
        with:
          persist-credentials: false
      - name: Set up Python
        uses: {setup_python}
        with:
          python-version: "3.11"
      - name: Validate manifest and documents
        run: python tools/nexuswave_ci_validate.py
      - name: Install the development tools
        run: python -m pip install -e ".[dev]"
      - name: Lint and type-check
        run: |
          python -m ruff check src tests
          python -m mypy
      - name: Test
        run: python -m pytest tests -q
"""}
    steps = {"build": [("pip", 'install -e ".[dev,gui]"')], "test": [("pytest", "tests -q")],
             "build-test": [("pip", 'install -e ".[dev,gui]"'), ("ruff", "check src tests"), ("mypy", ""), ("pytest", "tests -q")]}
    for script, lines in steps.items():
        sh = ["#!/usr/bin/env bash", "# NEXUSWAVE-UPDATER. Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.", "set -euo pipefail",
              'cd "$(dirname "${BASH_SOURCE[0]}")"', "[ -d .venv ] || python3 -m venv .venv", "source .venv/bin/activate"]
        bat = ["@echo off", "REM NEXUSWAVE-UPDATER. Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.", 'cd /d "%~dp0"',
               "if not exist .venv\\Scripts\\python.exe py -3 -m venv .venv", "if errorlevel 1 exit /b 1"]
        for module, arguments in lines:
            sh.append(f"python -m {module} {arguments}".rstrip())
            bat += [f".venv\\Scripts\\python.exe -m {module} {arguments}".rstrip(), "if errorlevel 1 exit /b 1"]
        files[f"{script}.sh"] = "\n".join(sh) + "\n"
        files[f"{script}.bat"] = "\n".join(bat) + "\n"
    files["run.sh"] = ("#!/usr/bin/env bash\n# NEXUSWAVE-UPDATER. Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.\n"
                       'cd "$(dirname "${BASH_SOURCE[0]}")"\nPY=python3\n[ -x .venv/bin/python ] && PY=.venv/bin/python\n'
                       'PYTHONPATH="$PWD/src" exec "$PY" -m nexuswave_updater.main "$@"\n')
    files["run.bat"] = ("@echo off\nREM NEXUSWAVE-UPDATER. Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.\n"
                        'cd /d "%~dp0"\nif "%~1"=="" (\n  wscript.exe //B "%~dp0run-gui.vbs"\n  exit /b\n)\nset "PYTHONPATH=%~dp0src"\nif exist .venv\\Scripts\\python.exe (\n  .venv\\Scripts\\python.exe -m nexuswave_updater.main %*\n'
                        ") else (\n  py -3 -m nexuswave_updater.main %*\n)\n")
    return files


# repositories with tests that run against a built NEXUSWAVE-SERVER (and its current main, never a fixed commit): what they run
SERVER_TESTS = {
    "NEXUSWAVE-SDK": ["npm ci", "python -m unittest discover -s tests -v", "npm test"],
    "NEXUSWAVE-TEST": ['python -m unittest discover -s tests -p "test_server*.py" -v'],
}


def server_job(name: str, checkout: str, setup_python: str, setup_node: str) -> str:
    run = "".join(f"          {line}\n" for line in SERVER_TESTS[name])
    return f"""
  server:
    name: Against the current NEXUSWAVE-SERVER
    runs-on: ubuntu-24.04
    timeout-minutes: 15
    steps:
      - name: Check out repository
        uses: {checkout}
        with:
          persist-credentials: false

      - name: Check out NEXUSWAVE-SERVER
        uses: {checkout}
        with:
          repository: JuanenRac/NEXUSWAVE-SERVER
          ref: main
          path: nexuswave-server
          persist-credentials: false

      - name: Set up Python
        uses: {setup_python}
        with:
          python-version: "3.11"

      - name: Set up Node.js
        uses: {setup_node}
        with:
          node-version: "22"

      - name: Build the server
        working-directory: nexuswave-server
        run: |
          npm ci
          npm run build

      - name: Test against it
        env:
          NEXUSWAVE_SERVER_DIR: ${{{{ github.workspace }}}}/nexuswave-server
        run: |
{run}"""


def shared_files(repo: Path) -> dict[str, str]:
    manifest = json.loads((repo / "nexuswave.project.json").read_text(encoding="utf-8"))
    name = manifest["name"]
    files: dict[str, str] = {}
    for source in sorted(TEMPLATES.rglob("*")):
        if source.is_file() and not source.name.startswith("LICENSE_"):
            relative = source.relative_to(TEMPLATES).as_posix()
            if relative.startswith("dot_"):
                relative = "." + relative[4:]
            files[relative] = source.read_text(encoding="utf-8").replace("@NAME@", name)
    if name in SERVER_TESTS:
        ci = files[".github/workflows/ci.yml"]
        uses = {action: re.search(rf"uses: ({action}@.+)", ci).group(1) for action in ("actions/checkout", "actions/setup-python", "actions/setup-node")}
        files[".github/workflows/ci.yml"] = ci + server_job(name, *uses.values())
    license_name = "LICENSE_CERN" if name == "NEXUSWAVE-HARDWARE" else "LICENSE_GPL"
    files["LICENSE"] = (TEMPLATES / license_name).read_text(encoding="utf-8")
    files[".github/workflows/codeql.yml"] = codeql(repo)
    files[".github/dependabot.yml"] = dependabot(repo)
    if repo != DOCS:
        for tool in TOOL_COPIES:
            files[f"tools/{tool}"] = (DOCS / "tools" / tool).read_text(encoding="utf-8")
    for command in ("build", "test", "build-test", "run"):
        files[f"{command}.sh"] = (
            "#!/usr/bin/env bash\n"
            f"# {name}. Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.\n"
            'here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"\n'
            f'exec python3 "$here/tools/nexuswave_project_tool.py" {command} "$here"\n')
        files[f"{command}.bat"] = (
            "@echo off\n"
            f"REM {name}. Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.\n"
            f'py -3 "%~dp0tools\\nexuswave_project_tool.py" {command} "%~dp0."\n'
            "exit /b %ERRORLEVEL%\n")
    if name == UPDATER:
        files.update(updater_files(CHECKOUT, SETUP_PYTHON))
    return files


def main(argv: list[str]) -> int:
    check_only = "--check" in argv
    stale = 0
    for repo in repositories():
        for relative, content in shared_files(repo).items():
            path = repo / relative
            data = content.encode("utf-8")
            if relative.endswith(".bat"):
                data = data.replace(b"\n", b"\r\n")
            current = path.read_bytes() if path.is_file() else b""
            if current.replace(b"\r\n", b"\n") == data.replace(b"\r\n", b"\n"):
                continue
            stale += 1
            if check_only:
                print(f"STALE {repo.name}/{relative}")
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
    print(f"{len(repositories())} repositories, {stale} file(s) {'differ' if check_only else 'written'}")
    return 1 if check_only and stale else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
