"""NEXUSWAVE-DOCS - the generators cover every repository and every language.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""
import json
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import make_brand
import make_figures
import make_readmes
from readme_src import common, meta


class GeneratorTest(unittest.TestCase):
    def test_texts_are_complete(self):
        self.assertEqual(set(make_readmes.TEXT), set(meta.REPOS))
        for key, languages in make_readmes.TEXT.items():
            self.assertEqual(len(languages), len(common.SUFFIXES), key)
            for entry in languages:
                self.assertEqual(len(entry), 5, key)
                self.assertTrue(all(entry), key)

    def test_own_states_are_complete(self):
        self.assertEqual(set(common.HONESTY_BY_REPO), set(common.STATUS_BY_REPO))
        for key, lines in common.HONESTY_BY_REPO.items():
            self.assertIn(key, meta.REPOS)
            self.assertEqual(len(lines), len(common.SUFFIXES), key)
            for _, areas, meanings in common.STATUS_BY_REPO[key]:
                self.assertEqual((len(areas), len(meanings)), (len(common.SUFFIXES),) * 2, key)

    def test_every_readme_has_the_same_sections(self):
        for key in meta.REPOS:
            counts = {make_readmes.render(key, i).count("\n## ") for i in range(len(common.SUFFIXES))}
            self.assertEqual(len(counts), 1, key)

    def test_banners_and_figures_are_valid_xml(self):
        logo = make_brand.parts()
        for key in meta.REPOS:
            ET.fromstring(make_brand.banner(key, logo))
            data = {"repository": meta.name_of(key), **{n: meta.REPOS[key][n] for n in ("inputs", "modules", "outputs")}}
            ET.fromstring(make_figures.architecture(data))
        ET.fromstring(make_brand.icon(logo))

    def test_structure_figure_lists_what_git_would_publish(self):
        with tempfile.TemporaryDirectory() as base:
            folder = Path(base)
            for name in ("src", "examples", "cache"):
                (folder / name).mkdir()
                (folder / name / "file.txt").write_text("x", encoding="utf-8")
            (folder / ".gitignore").write_text("cache/\n", encoding="utf-8")
            self.assertIn("cache/", [row[0] for row in make_figures.entries(folder)])  # not a repository: everything
            subprocess.run(["git", "init", "-q", str(folder)], check=True)
            self.assertEqual([row[0] for row in make_figures.entries(folder)], ["examples/", "src/"])

    def test_architecture_data_of_this_repository(self):
        data = json.loads((ROOT / "docs" / "architecture.json").read_text(encoding="utf-8"))
        self.assertEqual(data["modules"], meta.REPOS["DOCS"]["modules"])


if __name__ == "__main__":
    unittest.main()
