#!/bin/bash
# Run all algorithm problem tests
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PASS=0
FAIL=0
ERRORS=""

for dir in "$SCRIPT_DIR"/[0-9][0-9]_*/; do
    if [ -f "$dir/test_solution.py" ]; then
        name=$(basename "$dir")
        echo "=========================================="
        echo "Testing: $name"
        echo "=========================================="
        if (cd "$dir" && python -m pytest test_solution.py -v); then
            PASS=$((PASS + 1))
        else
            FAIL=$((FAIL + 1))
            ERRORS="$ERRORS\n  - $name"
        fi
        echo ""
    fi
done

echo "=========================================="
echo "SUMMARY"
echo "=========================================="
echo "Passed: $PASS"
echo "Failed: $FAIL"
if [ $FAIL -gt 0 ]; then
    echo -e "Failures:$ERRORS"
    exit 1
else
    echo "All tests passed!"
fi
