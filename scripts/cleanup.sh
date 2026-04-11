#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/utils/task.sh"
source "$SCRIPT_DIR/utils/subtask.sh"

NODE_RM='find . -name "node_modules" -type d -prune -exec rm -rf "{}" +'
VENV_RM='find . -name ".venv" -type d -prune -exec rm -rf "{}" +'
LOGS_RM='rm -f ./*.log'

run_task "🧹" "Project cleanup" "Project cleaned up!" "Project cleanup failed!"

run_subtask "📦" "node_modules" "Removing" "Removed" "Failed to remove" "$NODE_RM"
run_subtask "🐍" "python .venv" "Removing" "Removed" "Failed to remove" "$VENV_RM"
run_subtask "📝" "log files" "Removing" "Removed" "Failed to remove" "$LOGS_RM"
