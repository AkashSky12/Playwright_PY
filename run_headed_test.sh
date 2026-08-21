#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_ACTIVATE="$REPO_ROOT/.venv/bin/activate"
TEST_DIR="$REPO_ROOT/Source_Code/Playwright_Practice"
TEST_FILE="${TEST_FILE:-test_MoreUIValidations.py}"

if [[ ! -f "$VENV_ACTIVATE" ]]; then
  echo "Missing virtual environment at $VENV_ACTIVATE"
  echo "Create it with: python3 -m venv $REPO_ROOT/.venv"
  exit 1
fi

# Use the project interpreter so pytest-playwright options like --headed are available.
source "$VENV_ACTIVATE"
cd "$TEST_DIR"

python -m pytest -s "$TEST_FILE" --headed "$@"
