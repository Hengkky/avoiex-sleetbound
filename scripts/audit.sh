#!/usr/bin/env bash
set -euo pipefail

ROOT=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
cd "$ROOT"

echo "Checking shell syntax..."
while IFS= read -r -d '' file; do bash -n "$file"; done < <(find . -type f -name '*.sh' -print0)

echo "Checking JSON..."
while IFS= read -r -d '' file; do python3 -m json.tool "$file" >/dev/null; done \
    < <(find . -type f -name '*.json' -print0)

echo "Checking personal paths and likely secrets..."
if rg -n --hidden --glob '!.git/**' --glob '!scripts/audit.sh' \
    '(/home/[A-Za-z0-9._-]+|api[_-]?key|access[_-]?token|client[_-]?secret|BEGIN [A-Z ]*PRIVATE KEY)' .; then
    echo "Potential private data found" >&2
    exit 1
fi

echo "Checking oversized files..."
if find . -type f -size +95M -print -quit | grep -q .; then
    find . -type f -size +95M -print
    echo "Files larger than 95 MiB are not allowed" >&2
    exit 1
fi

echo "audit=PASS"
