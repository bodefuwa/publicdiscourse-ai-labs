#!/usr/bin/env bash
# Capture regression screenshots with Playwright (expects a running dev server).
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p reports/screenshots
npx playwright screenshot "${1:-http://localhost:3000}" "reports/screenshots/$(date +%Y%m%d-%H%M%S).png"
