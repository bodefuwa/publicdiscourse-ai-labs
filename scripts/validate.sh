#!/usr/bin/env bash
# Post-edit validation: lint + type checks on whatever tooling is present.
set -uo pipefail
cd "$(dirname "$0")/.."

status=0
if [ -f package.json ] && command -v npm >/dev/null; then
  npm run lint --if-present || status=1
fi
if command -v ruff >/dev/null; then
  ruff check labs/ 2>/dev/null || status=1
fi
exit $status
