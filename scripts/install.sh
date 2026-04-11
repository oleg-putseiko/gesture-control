#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(dirname "$SCRIPT_DIR")"

source "$SCRIPT_DIR/utils/subtask.sh"

# --- Node modules ---

run_subtask "📦" "node modules" \
  "Installing" "Installed" "Failed to install" \
  "npm install"

# --- Linters ---

run_subtask "🐶" "Husky" \
  "Installing" "Installed" "Failed to install" \
  'npx husky install > /dev/null 2>&1 && chmod +x ./.husky/*'

# --- Python dependencies ---

INSTALL_PY_DEPS_CMD="(python3 -m venv .venv || python -m venv .venv) && \
  ([ -f .venv/bin/python ] && .venv/bin/python -m pip install -r requirements.txt || \
  .venv/Scripts/python -m pip install -r requirements.txt)"

run_subtask "🐍" "Python dependencies" \
  "Installing" "Installed" "Failed to install" \
  "$INSTALL_PY_DEPS_CMD"

# --- AI Models ---

MODELS_DIR="$ROOT_DIR/models"
MODEL_NAME="hand_landmarker.task"
MODEL_URL="https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"

run_subtask "🤖" "AI Model \"$MODEL_NAME\"" \
  "Downloading" "Downloaded" "Failed to download" \
  "mkdir -p \"$MODELS_DIR\" && ([ -f \"$MODELS_DIR/$MODEL_NAME\" ] || curl -L -f -s \"$MODEL_URL\" -o \"$MODELS_DIR/$MODEL_NAME\")"
