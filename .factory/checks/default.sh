#!/usr/bin/env bash
set -e
echo "=== Default Checks ==="

# 1. Syntax check Python files
echo "[check] Python syntax..."
python3 -m py_compile app/main.py && echo "  OK"
python3 -m py_compile app/models.py && echo "  OK"

# 2. Check no trailing whitespace issues (simple)
echo "[check] Trailing whitespace..."
grep -rn ' $' app/ || echo "  OK (none found)"

echo "=== All checks passed ==="
