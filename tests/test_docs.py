"""NEXUSWAVE-DOCS - the common documents agree with each other and, when they are next to it, with the server.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SERVER = ROOT.parent / "NEXUSWAVE-SERVER"
CONTRACT = SERVER / "docs" / "contract" / "nexuswave-server.openapi.json"


class CommonDocumentsTest(unittest.TestCase):
    def test_links_between_documents_resolve(self):
        for path in DOCS.glob("*.md"):
            for target in re.findall(r"\]\(([^)#:]+)\)", path.read_text(encoding="utf-8")):
                with self.subTest(f"{path.name} -> {target}"):
                    self.assertTrue((path.parent / target).is_file())

    def test_every_repository_of_the_catalog_has_a_capability_row(self):
        names = json.loads((DOCS / "ecosystem.lock.json").read_text(encoding="utf-8"))
        matrix = (DOCS / "CAPABILITY_MATRIX.md").read_text(encoding="utf-8")
        found = set(re.findall(r"NEXUSWAVE-[A-Z-]+[A-Z]", json.dumps(names)))
        self.assertGreater(len(found), 20)
        for name in sorted(found):
            with self.subTest(name):
                self.assertIn(f"| {name} |", matrix)

    @unittest.skipUnless(CONTRACT.is_file(), "NEXUSWAVE-SERVER is not next to this repository")
    def test_the_routes_named_here_are_in_the_contract_of_the_server(self):
        paths = set(json.loads(CONTRACT.read_text(encoding="utf-8"))["paths"])
        paths.add("/api/v1/events")  # the WebSocket is described with the events, not in this file
        for path in DOCS.glob("*.md"):
            for route in re.findall(r"/api/v1/[a-z0-9/]*[a-z0-9]", path.read_text(encoding="utf-8")):
                with self.subTest(f"{path.name}: {route}"):
                    self.assertIn(route, paths)

    @unittest.skipUnless((SERVER / "src" / "config.ts").is_file(), "NEXUSWAVE-SERVER is not next to this repository")
    def test_the_ports_are_the_defaults_of_the_server(self):
        text = (DOCS / "CONFIGURATION.md").read_text(encoding="utf-8")
        for source, setting in (("src/config.ts", "NEXUSWAVE_PORT"), ("src/web/main.ts", "NEXUSWAVE_WEB_PORT")):
            port = re.search(setting + r' \|\| "(\d+)"', (SERVER / source).read_text(encoding="utf-8"))
            self.assertIsNotNone(port, setting)
            self.assertIn(f"| {port[1]} |", text)


if __name__ == "__main__":
    unittest.main()
