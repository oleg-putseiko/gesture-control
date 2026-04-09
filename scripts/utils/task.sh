#!/bin/bash

GLOBAL_SUCCESS_MSG=""
GLOBAL_FAILED_MSG=""

finish() {
  local exit_code=$?

  if [ $exit_code -eq 0 ]; then
    printf "\n✨ %s\n" "$GLOBAL_SUCCESS_MSG"
  else
    printf "\n❌ %s\n" "$GLOBAL_FAILED_MSG"
  fi
}

run_task() {
  local icon="$1"
  local task_name="$2"

  GLOBAL_SUCCESS_MSG="$3"
  GLOBAL_FAILED_MSG="$4"

  trap finish EXIT

  printf "%b %s\n\n" "$icon" "$task_name"
}
