#!/bin/sh
# Runs install.py with the first working Python 3.8+ (skips the Windows Store "python" placeholder).
# Usage: sh install.sh --category FRONTEND --preset core --project
dir=$(cd "$(dirname "$0")" && pwd)
for p in python3 python py; do
  if "$p" -c 'import sys; sys.exit(sys.version_info < (3, 8))' >/dev/null 2>&1; then
    exec "$p" "$dir/install.py" "$@"
  fi
done
echo "error: Python 3.8+ is required. Get it from https://www.python.org/downloads/" >&2
exit 1
