#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.."
command -v ruff >/dev/null && ruff check labs/
[ -f package.json ] && npm run lint --if-present
exit 0
