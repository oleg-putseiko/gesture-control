#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(dirname "$SCRIPT_DIR")"

if [ -f "$ROOT_DIR/venv/bin/python" ]; then
  VENV_PYTHON="$ROOT_DIR/venv/bin/python"
elif [ -f "$ROOT_DIR/venv/Scripts/python" ]; then
  VENV_PYTHON="$ROOT_DIR/venv/Scripts/python"
else
  echo -e "\033[0;31m❌ Error: Virtual environment not found at $ROOT_DIR/venv\033[0m"
  echo "Please run the setup script first."
  exit 1
fi

printf "\033[0;90m🚀 Starting application...\033[0m\n\n"

exec "$VENV_PYTHON" "$ROOT_DIR/src/main.py" "$@"
