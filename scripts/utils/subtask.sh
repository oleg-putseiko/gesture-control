#!/bin/bash

GREEN='\033[0;32m'
RED='\033[0;31m'
NC='\033[0m'

run_subtask() {
  local icon="$1"
  local subject="$2"
  local action="$3"
  local success_action="$4"
  local failed_action="$5"
  local command="$6"

  printf "   %b %s..." "$icon" "$action: $subject"

  if eval "$command" > /dev/null 2>&1; then
    # \r - в начало, \033[K - очистить строку до конца
    printf "\r${GREEN}   %b %s\033[K${NC}\n" "$icon" "$success_action: ${subject}"
  else
    printf "\r${RED}   %b %s\033[K${NC}\n" "$icon" "$failed_action: ${subject}"
    exit 1
  fi
}
