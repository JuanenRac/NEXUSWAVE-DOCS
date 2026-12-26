# =============================================================================
# NEXUSWAVE - tools/readme_src/tests.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""Automated tests that the CI of main runs in each repository (passed, not skipped) and the runner. A repository without a countable run has no row."""

LABEL = ['Tests', 'Pruebas', 'Tests', 'Tests', 'Test', 'テスト', '测试', 'Testes']

TESTS = {
    "API": (35, "`unittest`"),
    "AUDIO-DSP": (75, "`ctest`, `unittest`"),
    "CORE": (96, "`unittest`"),
    "DOCS": (15, "`unittest`"),
    "FIRMWARE": (21, "`ctest`, `unittest`"),
    "HARDWARE": (16, "`unittest`"),
    "HMI-NETWORK": (20, "`ctest`"),
    "HMI-LOCAL": (26, "`ctest`, `unittest`"),
    "MONITORING": (171, "`unittest`"),
    "NETWORK": (78, "`unittest`"),
    "NODE-AUDIO-PROCESSOR": (9, "`ctest`, `unittest`"),
    "NODE-IP-MPX": (41, "`ctest`, `unittest`"),
    "NODE-MONITOR": (17, "`ctest`, `unittest`"),
    "NODE-RDS": (16, "`ctest`, `unittest`"),
    "NODE-TRANSMITTER-CONTROL": (9, "`ctest`, `unittest`"),
    "SDK": (103, "`unittest`, `node --test`"),
    "SERVER": (271, "`node --test`"),
    "STUDIO": (152, "`node --test`"),
    "TEST": (95, "`unittest`"),
    "TOOLS": (127, "`unittest`"),
    "UI": (42, "`node --test`"),
    "UPDATER": (1217, "`pytest`"),
}
