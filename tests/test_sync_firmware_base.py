"""NEXUSWAVE-DOCS - the firmware base synchroniser follows the layout each locked copy has.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import sync_firmware_base as sync

FILES = {
    "core/topic.hpp": b"// topic\r\nint a;\r\n",
    "core/health.hpp": b"// health\n",
    "core/node.hpp": b'#include "health.hpp"\n',
    "esp/nexuswave_platform/network.cpp": b'#include "node.hpp"\n',
    "esp/nexuswave_platform/services.cpp": b"// services\n",
}
TEST_FILE = b"// shared test\n"
NETWORK = "components/nexuswave_platform/network.cpp"


def write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def build(base: Path, locked: list[str]) -> Path:
    src = base / "NEXUSWAVE-FIRMWARE"
    for name, data in FILES.items():
        write(src / "firmware_base" / name, data)
    write(src / "tests" / "test_basics.cpp", TEST_FILE)
    write(src / "firmware_base" / "manifest.json", json.dumps({"version": "0.0.2", "files": list(FILES)}).encode())
    copy = base / "NEXUSWAVE-X"
    old = {"source": "NEXUSWAVE-FIRMWARE", "version": "0.0.1", "files": {path: "0" * 64 for path in locked}}
    write(copy / "firmware_base.lock", (json.dumps(old, indent=2) + "\n").encode())
    (base / "NEXUSWAVE-OTHER").mkdir()
    return copy


class SyncTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)

    def run_tool(self, mode: str, *names: str) -> int:
        return sync.main([mode, "--base", str(self.base), *names])

    def test_platform_files_go_to_the_component_of_the_copy(self):
        for folder in ("components", "firmware/components"):
            with self.subTest(folder=folder), tempfile.TemporaryDirectory() as tmp:
                base = Path(tmp)
                copy = build(base, [f"{folder}/nexuswave_platform/network.cpp", "tests/test_basics.cpp"])
                self.assertEqual(sync.main(["--apply", "--base", tmp]), 0)
                self.assertEqual(sync.main(["--check", "--base", tmp]), 0)
                self.assertTrue((copy / folder / "nexuswave_platform" / "services.cpp").is_file())
                self.assertEqual((copy / "tests" / "test_basics.cpp").read_bytes(), TEST_FILE)
                # included headers come along, the ones nothing includes do not
                self.assertTrue((copy / "core" / "base" / "node.hpp").is_file())
                self.assertTrue((copy / "core" / "base" / "health.hpp").is_file())
                self.assertFalse((copy / "core" / "base" / "topic.hpp").exists())
                self.assertFalse((copy / "core" / "base" / "network.cpp").exists())

    def test_a_copy_of_headers_only_gets_nothing_else(self):
        copy = build(self.base, ["core/base/topic.hpp"])
        self.assertEqual(self.run_tool("--apply"), 0)
        self.assertEqual((copy / "core" / "base" / "topic.hpp").read_bytes(), b"// topic\nint a;\n")
        lock = json.loads((copy / "firmware_base.lock").read_text(encoding="utf-8"))
        self.assertEqual(lock["version"], "0.0.2")
        self.assertEqual(list(lock["files"]), ["core/base/topic.hpp"])
        self.assertEqual(lock["files"]["core/base/topic.hpp"], hashlib.sha256(b"// topic\nint a;\n").hexdigest())

    def test_crlf_checkout_is_not_a_difference(self):
        copy = build(self.base, [NETWORK])
        self.assertEqual(self.run_tool("--apply"), 0)
        for path in [p for p in copy.rglob("*") if p.is_file()]:
            path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
        self.assertEqual(self.run_tool("--check"), 0)

    def test_check_does_not_write(self):
        copy = build(self.base, ["core/base/topic.hpp"])
        write(copy / "core" / "base" / "topic.hpp", b"old\n")
        self.assertEqual(self.run_tool("--check"), 1)
        self.assertEqual((copy / "core" / "base" / "topic.hpp").read_bytes(), b"old\n")

    def test_paths_without_source_or_outside_the_copy_are_refused(self):
        for path in ("core/base/unknown.hpp", "../core/base/topic.hpp", "src/topic.hpp"):
            with self.subTest(path=path), tempfile.TemporaryDirectory() as tmp:
                copy = build(Path(tmp), [path])
                before = (copy / "firmware_base.lock").read_bytes()
                self.assertEqual(sync.main(["--apply", "--base", tmp]), 1)
                self.assertEqual((copy / "firmware_base.lock").read_bytes(), before)

    def test_only_locked_copies_are_listed(self):
        build(self.base, [])
        self.assertEqual([p.name for p in sync.copies(self.base)], ["NEXUSWAVE-X"])

    def test_unknown_copy_is_refused(self):
        build(self.base, [])
        self.assertEqual(self.run_tool("--check", "NEXUSWAVE-NOPE"), 2)


if __name__ == "__main__":
    unittest.main()
