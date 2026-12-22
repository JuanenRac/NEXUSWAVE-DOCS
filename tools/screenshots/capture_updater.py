#!/usr/bin/env python3
"""NEXUSWAVE - takes the pictures of the updater window from the running program.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.

    QT_QPA_PLATFORM=offscreen QT_QUICK_BACKEND=software python capture_updater.py WORKSPACE OUTPUT

The updater has to be installed with its `gui` extra. WORKSPACE holds the NEXUSWAVE repositories side by side; what the
window lists is what it finds there and on GitHub at that moment (GITHUB_TOKEN only raises the request limit).
"""
from __future__ import annotations

import os
import sys
import time
from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine, QQmlExpression
from PySide6.QtQuick import QQuickWindow  # noqa: F401 - without it the window has no grabWindow

from nexuswave_updater import qt_gui

workspace = Path(sys.argv[1]).resolve()
output = Path(sys.argv[2]).resolve() / "UPDATER"
output.mkdir(parents=True, exist_ok=True)

app = QGuiApplication(sys.argv)
engine = QQmlApplicationEngine()
bridge = qt_gui.UpdaterBridge(workspace)
bridge.setLanguage("en")
engine.rootContext().setContextProperty("backend", bridge)
engine.load(QUrl.fromLocalFile(str(Path(qt_gui.__file__).with_name("qml") / "Main.qml")))
window = engine.rootObjects()[0]


def settle(seconds: float) -> None:
    end = time.time() + seconds
    while time.time() < end:
        app.processEvents()
        time.sleep(0.05)


def evaluate(expression: str) -> None:
    QQmlExpression(engine.contextForObject(window), window, expression).evaluate()


def picture(name: str) -> None:
    settle(2)
    image = window.grabWindow()
    assert not image.isNull() and image.save(str(output / name)), name
    print(f"UPDATER/{name}")


window.setProperty("visibility", 2)  # a normal window, not maximized
window.setWidth(1920)
window.setHeight(1080)
settle(3)
end = time.time() + 180
while bridge.busy and time.time() < end:
    settle(1)
# On Linux the list starts filtered to the server category while the box says "All": ask for all.
bridge.setDeploy("all")
bridge.selectProject("NEXUSWAVE-STUDIO")
picture("updater-window.png")
evaluate("aboutDialog.open()")
picture("updater-about.png")
os._exit(0)  # the engine and the bridge are torn down in no particular order otherwise
