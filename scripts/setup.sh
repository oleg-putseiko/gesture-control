#!/bin/bash

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/utils/task.sh"

# --- Node.js Version ---
bash ./scripts/validate-node.sh

# --- Python Version ---
bash ./scripts/validate-python.sh

run_task "🚀" "Project setup" "Project setup complete!" "Project setup failed!"

# --- Dependencies & AI Models ---
bash ./scripts/install.sh

# --- Environments ---
bash ./scripts/init-env.sh
