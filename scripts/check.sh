#!/bin/bash
# Every check. `uq-release check bucklerStore` (uQ's scripts/uq-release) runs it in a clean container with
# everything it needs (scripts/release.conf).
set -euxo pipefail
uv sync --locked --extra dev
uv run ruff check scripts tests
uv run python scripts/build_index.py --check
uv run pytest -q
