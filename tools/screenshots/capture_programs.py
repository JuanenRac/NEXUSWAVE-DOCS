#!/usr/bin/env python3
"""NEXUSWAVE - takes the pictures of the command line programs, the pages and the components from the running software.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.

    python capture_programs.py WORKSPACE OUTPUT

WORKSPACE holds the NEXUSWAVE repositories side by side; NEXUSWAVE-SERVER and NEXUSWAVE-UI have had `npm ci`, and UI also
react-dom. OUTPUT gets one folder per repository. A picture of a command is the text it really printed, set on a dark page;
nothing is typed by hand. Needs playwright with Chromium, a C++ compiler and cmake.
"""
from __future__ import annotations

import html
import os
import secrets
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

WORKSPACE = Path(sys.argv[1]).resolve()
OUTPUT = Path(sys.argv[2]).resolve()
HERE = Path(__file__).resolve().parent
PORT = 18090
SERVER_URL = f"http://127.0.0.1:{PORT}"
PYTHON = sys.executable


def repo(name: str) -> Path:
    return WORKSPACE / f"NEXUSWAVE-{name}"


def run(command: list[str], cwd: Path, source: str | None = None, keep: str | None = None, limit: int = 40) -> str:
    """Runs a command and gives back what it printed; a command that fails without printing stops the capture."""
    env = {**os.environ, "PYTHONPATH": str(cwd / source)} if source else dict(os.environ)
    done = subprocess.run(command, cwd=cwd, env=env, capture_output=True, text=True, timeout=600)
    lines = (done.stdout + done.stderr).rstrip().splitlines()
    if keep:
        lines = [line for line in lines if keep in line]
    if not lines:
        raise SystemExit(f"{command} printed nothing (exit {done.returncode})")
    if len(lines) > limit:
        lines = lines[:limit] + [f"... ({len(lines) - limit} more lines)"]
    return "\n".join(lines)


def terminal(page, name: str, file: str, blocks: list[tuple[str, str]]) -> None:
    """One picture with each command line followed by its output."""
    body = "\n\n".join(f'<b>$ {html.escape(command)}</b>\n{html.escape(text)}' for command, text in blocks)
    page.set_viewport_size({"width": 1000, "height": 200})
    page.set_content('<!doctype html><meta charset="utf-8"><style>body{margin:0;background:#020817;color:#e2e8f0}'
                     'pre{margin:0;padding:20px;font:14px/1.45 "DejaVu Sans Mono",monospace;white-space:pre-wrap;word-break:break-all}'
                     f'b{{color:#38bdf8}}</style><pre>{body}</pre>')
    (OUTPUT / name).mkdir(parents=True, exist_ok=True)
    page.screenshot(path=str(OUTPUT / name / file), full_page=True)
    print(f"{name}/{file}")


def commands(page) -> None:
    tools = [PYTHON, "-m", "nexuswave_tools"]
    terminal(page, "TOOLS", "tools-report.png", [
        ("python -m nexuswave_tools report ..", run(tools + ["report", str(WORKSPACE)], repo("TOOLS"), "src")),
        ("python -m nexuswave_tools check .. ; echo exit code $?", run([PYTHON, "-c", "from nexuswave_tools.cli import main; import sys; code = main(['check', sys.argv[1]]); print(f'exit code {code}')", str(WORKSPACE)], repo("TOOLS"), "src")),
    ])
    terminal(page, "MONITORING", "monitoring-alarm.png", [
        ("python -m nexuswave_monitoring --high 10 4 9 12 14 8 3",
         run([PYTHON, "-m", "nexuswave_monitoring", "--high", "10", "4", "9", "12", "14", "8", "3"], repo("MONITORING"), "src")),
    ])
    network = [PYTHON, "-m", "nexuswave_network"]
    terminal(page, "NETWORK", "network-policy.png", [
        (f"python -m nexuswave_network {url}", run(network + [url], repo("NETWORK"), "src"))
        for url in ("mqtt://127.0.0.1:1883", "http://example.com", "https://example.com", "ftp://example.com")
    ])
    simulator = [PYTHON, "-m", "nexuswave_test"]
    terminal(page, "TEST", "test-simulator.png", [
        ("python -m nexuswave_test --node-id sim-1 --count 2", run(simulator + ["--node-id", "sim-1", "--count", "2"], repo("TEST"), "src")),
        ("python -m nexuswave_test --list-scenarios", run(simulator + ["--list-scenarios"], repo("TEST"), "src")),
    ])
    dsp = repo("AUDIO-DSP")
    subprocess.run(["cmake", "-S", "tests", "-B", "build/tests", "-DCMAKE_BUILD_TYPE=Release"], cwd=dsp, check=True, capture_output=True)
    subprocess.run(["cmake", "--build", "build/tests", "--parallel"], cwd=dsp, check=True, capture_output=True)
    terminal(page, "AUDIO-DSP", "audio-dsp-measurements.png", [
        ("python tests/test_measurements.py | grep MEASURED   # composite written and measured on a PC",
         run([PYTHON, "tests/test_measurements.py"], dsp, keep="MEASURED", limit=45)),
    ])


def server_pictures(page) -> None:
    token = secrets.token_hex(24)
    env = {**os.environ, "NEXUSWAVE_HOST": "127.0.0.1", "NEXUSWAVE_PORT": str(PORT), "NEXUSWAVE_INGEST_TOKEN": token, "NEXUSWAVE_SIMULATE_CHAIN": "1", "NEXUSWAVE_MQTT_URL": ""}
    server = subprocess.Popen(["node", "--import", "tsx", "src/server.ts"], cwd=repo("SERVER"), env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    try:
        started = server.stdout.readline().strip()
        for node in ("audio-dsp-sim", "ip-mpx-sim"):
            beat = run([PYTHON, "-m", "nexuswave_test", "--node-id", node, "--count", "1"], repo("TEST"), "src")
            request = urllib.request.Request(f"{SERVER_URL}/api/v1/messages", beat.encode(), {"authorization": f"Bearer {token}", "content-type": "application/json"})
            with urllib.request.urlopen(request, timeout=10) as answer:
                assert answer.status == 202
        time.sleep(1)

        def get(route: str) -> str:
            with urllib.request.urlopen(SERVER_URL + route, timeout=10) as answer:
                return answer.read().decode()

        terminal(page, "SERVER", "server-api.png", [("node --import tsx src/server.ts   # with NEXUSWAVE_SIMULATE_CHAIN=1", started)] + [
            (f"curl {SERVER_URL}{route}", get(route)) for route in ("/healthz", "/api/v1/info", "/api/v1/nodes", "/api/v1/chain")])
        terminal(page, "SDK", "sdk-chain-example.png", [
            (f"python examples/chain.py {SERVER_URL}", run([PYTHON, "examples/chain.py", SERVER_URL], repo("SDK"))),
        ])
    finally:
        server.terminate()


def pages(page) -> None:
    """The static node panels, opened from their own files, and the chain view component of the UI library."""
    for name, file in (("HMI-LOCAL", "hmi-panel.png"), ("NODE-IP-MPX", "ip-mpx-panel.png")):
        page.set_viewport_size({"width": 480, "height": 320})
        page.goto((repo(name) / "panel" / "index.html").as_uri())
        (OUTPUT / name).mkdir(parents=True, exist_ok=True)
        page.screenshot(path=str(OUTPUT / name / file), full_page=True)
        print(f"{name}/{file}")
    ui = repo("UI")
    harness = ui / "picture-harness.tsx"
    harness.write_bytes((HERE / "ui_harness.tsx").read_bytes())
    subprocess.run(["npx", "--yes", "esbuild@0.28.2", harness.name, "--bundle", "--outfile=picture-harness.js", "--jsx=automatic", "--loader:.json=json"], cwd=ui, check=True)
    (ui / "picture-harness.html").write_text('<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="src/tokens.css"><link rel="stylesheet" href="picture-harness.css">'
                                             '<div id="root" style="padding:16px;display:grid;gap:16px"></div><script src="picture-harness.js"></script>', encoding="utf-8")
    if not (ui / "picture-harness.css").is_file():
        (ui / "picture-harness.css").write_text("", encoding="utf-8")
    page.set_viewport_size({"width": 640, "height": 300})
    page.goto((ui / "picture-harness.html").as_uri())
    page.locator(".nx-chain").first.wait_for()
    (OUTPUT / "UI").mkdir(parents=True, exist_ok=True)
    page.screenshot(path=str(OUTPUT / "UI" / "ui-chain-view.png"), full_page=True)
    print("UI/ui-chain-view.png")


def main() -> int:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_context(color_scheme="dark", locale="en-GB").new_page()
        commands(page)
        server_pictures(page)
        pages(page)
        browser.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
