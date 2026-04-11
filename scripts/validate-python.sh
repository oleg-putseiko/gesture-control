#!/bin/bash

MIN_PYTHON_VERSION='3.12.13'

RED='\033[0;31m'
NC='\033[0m'

if ! python3 -c "
import sys
req = list(map(int, '$MIN_PYTHON_VERSION'.split('.')))
cur = list(sys.version_info[:3])
is_valid = (cur[0] == req[0]) and (cur[1] > req[1] or (cur[1] == req[1] and cur[2] >= req[2]))
sys.exit(0 if is_valid else 1)
" 2> /dev/null; then
  current_python_version=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:3])))' 2> /dev/null || echo "not found")
  printf "${RED}   ❌ Error: Python version mismatch!${NC}\n"
  printf "      Required: ^$MIN_PYTHON_VERSION\n"
  printf "      Current:   $current_python_version\n\n"
  printf "      Please install Python v$MIN_PYTHON_VERSION or higher (but within v3.x).\n"
  exit 1
fi
