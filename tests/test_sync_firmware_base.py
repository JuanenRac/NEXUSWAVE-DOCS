"""NEXUSWAVE-DOCS - the firmware base synchroniser copies the headers and rewrites the lock.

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

FILES = {"topic.hpp": b"// topic\r\nint a;\r\n", "health.hpp": b"// health\n"}


def build(base: Path) -> Path:
    src = base / "NEXUSWAVE-FIRMWARE" / "firmware_base"
    (src / "core").mkdir(parents=True)
    for name, data in FILES.items():
        (src / "core" / name).write_bytes(data)
    manifest = {"version": "0.0.2", "files": [f"core/{n}" for n in sorted(FILES)]}
    (src / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    copy = base / "NEXUSWAVE-X"
    (copy / "core" / "base").mkdir(parents=True)
    (copy / "core" / "base" / "topic.hpp").write_bytes(b"old\n")
    old = {"source": "NEXUSWAVE-FIRMWARE", "version": "0.0.1", "files": {"core/base/topic.hpp": "0" * 64}}
    (copy / "firmware_base.lock").write_text(json.dumps(old, indent=2) + "\n", encoding="utf-8")
    (base / "NEXUSWAVE-OTHER").mkdir()
    return copy


class SyncTest(unittest.TestCase):
    def test_check_then_apply_then_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            copy = build(base)
            self.assertEqual(sync.main(["--check", "--base", tmp]), 1)
            self.assertEqual(sync.main(["--apply", "--base", tmp]), 0)
            self.assertEqual(sync.main(["--check", "--base", tmp]), 0)
            topic = (copy / "core" / "base" / "topic.hpp").read_bytes()
            self.assertEqual(topic, b"// topic\nint a;\n")
            lock = json.loads((copy / "firmware_base.lock").read_text(encoding="utf-8"))
            self.assertEqual(lock["version"], "0.0.2")
            self.assertEqual(lock["files"]["core/base/topic.hpp"], hashlib.sha256(topic).hexdigest())
            self.assertEqual(list(lock["files"])[0], "core/base/topic.hpp")
            self.assertIn("core/base/health.hpp", lock["files"])

    def test_check_does_not_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy = build(Path(tmp))
            sync.main(["--check", "--base", tmp])
            self.assertEqual((copy / "core" / "base" / "topic.hpp").read_bytes(), b"old\n")
            self.assertFalse((copy / "core" / "base" / "health.hpp").exists())

    def test_only_locked_copies_are_listed(self):
        with tempfile.TemporaryDirectory() as tmp:
            build(Path(tmp))
            names = [p.name for p in sync.copies(Path(tmp))]
            self.assertEqual(names, ["NEXUSWAVE-X"])

    def test_unknown_copy_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            build(Path(tmp))
            self.assertEqual(sync.main(["--check", "--base", tmp, "NEXUSWAVE-NOPE"]), 2)


if __name__ == "__main__":
    unittest.main()
