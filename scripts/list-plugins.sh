#!/bin/bash

PLUGINS_DIR="src/plugins"

GRAY='\033[90m'
NC='\033[0m'

count=0
output=""

if [ ! -d "$PLUGINS_DIR" ]; then
  printf "⚠️ ${GRAY}Plugin directory \"%s\" not found.${NC}\n" "$PLUGINS_DIR"
  exit 1
fi

for file in "$PLUGINS_DIR"/*.py; do
  [ -f "$file" ] || continue

  filename=$(basename "$file")

  if [[ "$filename" == __* ]]; then
    continue
  fi

  name=$(grep -m 1 -E "['\"]name['\"] *:" "$file" | sed -E "s/.*['\"]name['\"] *: *['\"]([^'\"]+)['\"].*/\1/" | tr -d '\r')
  desc=$(grep -m 1 -E "['\"]description['\"] *:" "$file" | sed -E "s/.*['\"]description['\"] *: *['\"]([^'\"]+)['\"].*/\1/" | tr -d '\r')

  if [ -n "$name" ] && [ -n "$desc" ]; then
    output+="   ${GRAY}-${NC} ${name}\n     ${GRAY}${desc}${NC}\n\n"
    ((count++))
  fi
done

printf "🧩 Plugins (%d):\n\n" "$count"
if [ "$count" -gt 0 ]; then
  printf "%b" "$output"
fi
