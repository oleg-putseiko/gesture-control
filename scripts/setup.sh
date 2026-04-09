#!/bin/bash

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/utils/task.sh"

REQUIRED_NODE_VERSION='24.14.1'
RED='\033[0;31m'
NC='\033[0m'

# --- Node.js Version ---
current_node_version=$(node -v)
if [ "$current_node_version" != "v$REQUIRED_NODE_VERSION" ]; then
  printf "${RED}   ❌ Error: Node.js version mismatch!${NC}\n"
  printf "      Required: v$REQUIRED_NODE_VERSION\n"
  printf "      Current:  $current_node_version\n\n"
  printf "      Please run 'volta pin node@$REQUIRED_NODE_VERSION' to sync your environment.\n"
  exit 1
fi

run_task "🚀" "Project setup" "Project setup complete!" "Project setup failed!"

# --- Dependencies & AI Models ---
bash ./scripts/install.sh

# --- Environments ---
bash ./scripts/init-env.sh
