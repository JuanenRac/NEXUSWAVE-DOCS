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
    "FIRMWARE": (25, "`ctest`, `unittest`"),
    "HARDWARE": (16, "`unittest`"),
    "HMI-LOCAL": (23, "`ctest`, `unittest`"),
    "MONITORING": (129, "`unittest`"),
    "NETWORK": (78, "`unittest`"),
    "NODE-AUDIO-PROCESSOR": (8, "`ctest`, `unittest`"),
    "NODE-IP-MPX": (34, "`ctest`, `unittest`"),
    "NODE-MONITOR": (13, "`ctest`, `unittest`"),
    "NODE-RDS": (10, "`ctest`, `unittest`"),
    "NODE-TRANSMITTER-CONTROL": (7, "`ctest`, `unittest`"),
    "SDK": (113, "`unittest`, `node --test`"),
    "SERVER": (210, "`node --test`"),
    "STUDIO": (139, "`node --test`, Playwright"),
    "TEST": (126, "`unittest`"),
    "TOOLS": (102, "`unittest`"),
    "UI": (42, "`node --test`"),
    "UPDATER": (1217, "`pytest`"),
}
