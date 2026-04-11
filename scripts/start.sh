#!/bin/bash

OS="$(uname -s)"

case "${OS}" in
  Linux*)
    source .venv/bin/activate
    ;;
  Darwin*)
    source .venv/bin/activate
    ;;
  CYGWIN* | MINGW32* | MSYS* | MINGW*)
    source .venv/Scripts/activate
    ;;
  *)
    echo "Unsupported OS: ${OS}"
    exit 1
    ;;
esac

printf "\033[0;90m🚀 Starting application...\033[0m\n\n"

python src/main.py
