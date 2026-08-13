from __future__ import annotations

import json
import sys
from pathlib import Path


EXCLUDED = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    ".pytest_cache",
    ".coverage",
    "htmlcov",
    "build",
    "dist",
}

TEXT_SUFFIXES = {
    ".py",
    ".json",
    ".yaml",
    ".yml",
    ".toml",
    ".md",
    ".txt",
    ".csv",
    ".tsv",
}


def measure(root: Path) -> dict[str, int]:
    files = [
        path
        for path in root.rglob("*")
        if path.is_file() and not ({part.casefold() for part in path.relative_to(root).parts} & EXCLUDED)
    ]
    lines = 0
    for path in files:
        if path.suffix.casefold() not in TEXT_SUFFIXES:
            continue
        lines += len(path.read_text(encoding="utf-8").splitlines())
    return {"files": len(files), "bytes": sum(path.stat().st_size for path in files), "lines": lines}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python measure.py <subject-root>")
    print(json.dumps(measure(Path(sys.argv[1]).resolve()), sort_keys=True))

