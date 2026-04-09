#!/bin/bash

GREEN='\033[0;32m'
GRAY='\033[0;90m'
NC='\033[0m'

echo "   📝 Environment files:"

find . -type f -name ".env.example" 2> /dev/null | while read -r EXAMPLE_FILE; do
  DIR=$(dirname "$EXAMPLE_FILE")
  ENV_FILE="$DIR/.env"

  if [ ! -f "$ENV_FILE" ]; then
    cp "$EXAMPLE_FILE" "$ENV_FILE"
    printf "\r${GREEN}      📃 %-45s${NC}\n" "Created: $ENV_FILE"
  else
    printf "\r${GRAY}      📃 %-45s${NC}\n" "Skipped: $ENV_FILE (already exists)"
  fi
done
