#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_ACTIVATE="$REPO_ROOT/.venv/bin/activate"
TEST_FILE="${TEST_FILE:-Source_Code/Playwright_Practice/test_MoreUIValidations.py}"

if [[ ! -f "$VENV_ACTIVATE" ]]; then
  echo "Missing virtual environment at $VENV_ACTIVATE"
  echo "Create it with: python3 -m venv $REPO_ROOT/.venv"
  exit 1
fi

# Activate the project interpreter so Playwright and pytest-playwright come from the same environment.
source "$VENV_ACTIVATE"

if ! python -m pip show playwright pytest-playwright >/dev/null 2>&1; then
  echo "Playwright packages are missing from the project venv. Installing them now..."
  python -m pip install playwright pytest-playwright
fi

echo "Reinstalling Chromium browser bundle..."
python -m playwright uninstall chromium || true
python -m playwright install chromium

echo "Clearing macOS quarantine metadata from Playwright browsers..."
xattr -dr com.apple.quarantine "$HOME/Library/Caches/ms-playwright" || true

echo "Running test: $TEST_FILE"
python -m pytest -s "$TEST_FILE" --headed "$@"
