# =============================================================================
# NEXUSWAVE - tools/readme_src/tests.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""Automated tests that the CI of main runs in each repository (passed, not skipped) and the runner. A repository without a countable run has no row."""

LABEL = ['Tests', 'Pruebas', 'Tests', 'Tests', 'Test', 'テスト', '测试', 'Testes']

TESTS = {
    "API": (34, "`unittest`"),
    "AUDIO-DSP": (62, "`ctest`, `unittest`"),
    "CORE": (96, "`unittest`"),
    "DOCS": (15, "`unittest`"),
    "FIRMWARE": (9, "`ctest`, `unittest`"),
    "HARDWARE": (16, "`unittest`"),
    "HMI-LOCAL": (22, "`ctest`, `unittest`"),
    "MONITORING": (129, "`unittest`"),
    "NETWORK": (78, "`unittest`"),
    "NODE-AUDIO-PROCESSOR": (8, "`ctest`, `unittest`"),
    "NODE-IP-MPX": (22, "`ctest`, `unittest`"),
    "NODE-MONITOR": (12, "`ctest`, `unittest`"),
    "NODE-RDS": (10, "`ctest`, `unittest`"),
    "NODE-TRANSMITTER-CONTROL": (7, "`ctest`, `unittest`"),
    "SDK": (112, "`unittest`, `node --test`"),
    "SERVER": (200, "`node --test`"),
    "STUDIO": (128, "`node --test`, Playwright"),
    "TEST": (126, "`unittest`"),
    "TOOLS": (101, "`unittest`"),
    "UI": (42, "`node --test`"),
    "UPDATER": (1217, "`pytest`"),
}
