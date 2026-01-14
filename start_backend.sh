#!/usr/bin/env bash
# Simple helper to run the FastAPI stub locally.
# Usage: ./start_backend.sh

set -euo pipefail

if ! command -v uvicorn >/dev/null 2>&1; then
  echo "uvicorn not installed. Install dependencies with:"
  echo "  python3 -m pip install --user -r requirements.txt"
  exit 1
fi

uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
