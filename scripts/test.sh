#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.."
if command -v pytest >/dev/null && ls labs/*/tests 2>/dev/null | grep -q .; then
  pytest labs/ -q || exit 1
fi
[ -f package.json ] && { npm test --if-present || exit 1; }
exit 0
