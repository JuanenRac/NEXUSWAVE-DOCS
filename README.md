<p align="center">
  <img src="images/NEXUSWAVE_BANNER.svg" alt="NEXUSWAVE-DOCS banner" width="100%">
</p>

# NEXUSWAVE-DOCS

<p align="center">
  <b>English</b> |
  <a href="README_spa.md">Español</a> |
  <a href="README_deu.md">Deutsch</a> |
  <a href="README_fra.md">Français</a> |
  <a href="README_ita.md">Italiano</a> |
  <a href="README_jpn.md">日本語</a> |
  <a href="README_zho.md">简体中文</a> |
  <a href="README_por.md">Português</a>
</p>

### Documentation, brand and README generator of NEXUSWAVE

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL--3.0--or--later-0284c7.svg" alt="License">
  <img src="https://img.shields.io/badge/Version-0.0.1-1d4ed8.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-scaffolding-94a3b8.svg" alt="Maturity">
</p>

---

**Where it stands:** version 0.0.1 is a skeleton. What exists is a minimal structure with its tests; the features described below are planned. Nothing has been tried on real hardware.

## Overview

NEXUSWAVE is a modular platform of nodes, subsystems and tools to generate, process, distribute, monitor and control analog FM broadcast. It works with MPX baseband; it does not generate or amplify RF.

This repository keeps the public documentation of the ecosystem, the brand, and the scripts that write the eight READMEs, the banners and the diagrams of every NEXUSWAVE repository, so that they can be regenerated when the information changes.

The DT monogram of the logo belongs to Digit@lion Technologies.

<p align="center">
  <img src="images/NEXUSWAVE_ECOSYSTEM.svg" alt="NEXUSWAVE" width="100%">
</p>

## Project status

🟢 Done and verified · 🟡 Works, with known limits · 🟠 Partly done or not verified yet · 🔴 Not done

| Area | State | What it means here |
|---|---|---|
| Software | 🟠 | A minimal skeleton; the planned features are not written. |
| Tests | 🟠 | Tests cover only the skeleton. |
| Hardware | 🔴 | Nothing has run on real hardware. |
| Documentation | 🟠 | Eight READMEs and first notes; it will grow with the code. |

## Planned scope

- Architecture, interfaces, compatibility and security documents
- README, banner and diagram generator for all repositories
- Shared validation and tool files copied into every repository

## Architecture

<p align="center">
  <img src="images/architecture.svg" alt="NEXUSWAVE-DOCS - Architecture" width="100%">
</p>

Main parts: README generator, Brand builder, Figure builder, Shared checks.

## Repository structure

<p align="center">
  <img src="images/repository-structure.svg" alt="NEXUSWAVE-DOCS - Repository structure" width="100%">
</p>

## Getting started

Clone the repository and run the check and the tests (Python 3.11 or newer; the other tools depend on the language of the repository):

```bash
git clone https://github.com/JuanenRac/NEXUSWAVE-DOCS.git
cd NEXUSWAVE-DOCS
python tools/nexuswave_ci_validate.py
python tools/nexuswave_project_tool.py build-test .
```

## Ground rules

- Nothing here is validated on real hardware; results come from documents, tests or simulators.
- Critical protections are physical or in an independent controller; no role or command overrides them, and every node keeps local autonomy.
- Use a dummy load or no RF stage on the bench and follow the law of your country.

## Related repositories

[NEXUSWAVE-CORE](https://github.com/JuanenRac/NEXUSWAVE-CORE) · [NEXUSWAVE-API](https://github.com/JuanenRac/NEXUSWAVE-API)

## License

GPL-3.0-or-later. See [LICENSE](LICENSE). Check the licences of third-party code before reusing it.
