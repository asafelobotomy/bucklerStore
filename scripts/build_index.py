#!/usr/bin/env python3
"""Write index.json from catalog/*.yaml and the files under fonts/.

Usage: uv run python scripts/build_index.py [--check]
  --check  fail if index.json is not what the catalog builds (scripts/check.sh runs this).
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import json

from catalog import INDEX, CatalogError, build, check_revisions, render


def main(argv: list[str]) -> int:
    index = build()
    text = render(index)
    if INDEX.is_file():
        try:
            check_revisions(json.loads(INDEX.read_text(encoding="utf-8")), index)
        except CatalogError as exc:
            print(exc, file=sys.stderr)
            return 1
    if "--check" in argv:
        if not INDEX.is_file() or INDEX.read_text(encoding="utf-8") != text:
            print("index.json is out of date: run scripts/build_index.py", file=sys.stderr)
            return 1
        return 0
    INDEX.write_text(text, encoding="utf-8")
    print(f"wrote {INDEX.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
