from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent


class ManifestTests(unittest.TestCase):
    def test_manifesto_cobre_inventario_e_hashes(self) -> None:
        manifest = json.loads((ROOT / "MANIFEST.json").read_text(encoding="utf-8"))
        declared = manifest["files"]
        actual = {
            path.relative_to(ROOT).as_posix()
            for path in ROOT.rglob("*")
            if path.is_file()
            and path.name != "MANIFEST.json"
            and "__pycache__" not in path.parts
        }
        self.assertEqual(set(declared), actual)
        for relative, expected in declared.items():
            digest = hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()
            self.assertEqual(expected, digest, relative)

    def test_manifesto_declara_todos_os_testes_sem_skip(self) -> None:
        manifest = json.loads((ROOT / "MANIFEST.json").read_text(encoding="utf-8"))
        tests = manifest["tests"]
        self.assertEqual(len(tests), len(set(tests)))
        self.assertGreaterEqual(len(tests), 12)
        sources = "\n".join(
            path.read_text(encoding="utf-8") for path in ROOT.glob("test_*.py")
        )
        forbidden = ["@unittest." + "skip", "@unittest." + "expectedFailure"]
        for marker in forbidden:
            self.assertNotIn(marker, sources)


if __name__ == "__main__":
    unittest.main()
