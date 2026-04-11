#!/bin/bash

MIN_NODE_VERSION='24.14.1'

RED='\033[0;31m'
NC='\033[0m'

# --- Node.js Version ---
current_node_version=$(node -v)
if ! node -e "
  const [req, cur] = ['$MIN_NODE_VERSION', process.versions.node];
  const r = req.split('.').map(Number);
  const c = cur.split('.').map(Number);
  const isValid = (c[0] === r[0]) &&
                  (c[1] > r[1] || (c[1] === r[1] && c[2] >= r[2]));
  process.exit(isValid ? 0 : 1);
" 2> /dev/null; then
  printf "${RED}   ❌ Error: Node.js version mismatch!${NC}\n"
  printf "      Required: ^$MIN_NODE_VERSION\n"
  printf "      Current:  $current_node_version\n\n"
  printf "      Please run 'volta pin node@$MIN_NODE_VERSION' to sync your environment.\n"
  exit 1
fi
