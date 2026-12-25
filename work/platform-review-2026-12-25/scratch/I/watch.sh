#!/usr/bin/env bash
# newest intel run record against a ceiling. $1 = now (epoch), $2 = hours
set -euo pipefail
last=$(git ls-tree -r --name-only HEAD runs/ | grep -oE '[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{4}Z-intel' | sort | tail -1)
t=$(date -u -d "${last:0:10} ${last:11:2}:${last:13:2}" +%s)
age=$(( (${1:-$(date +%s)} - t) / 3600 ))
echo "newest intel fire ${last}, ${age} h ago (ceiling ${2:-36} h)"
if [ "$age" -gt "${2:-36}" ]; then echo "::error::no intel fire for ${age} h"; exit 1; fi
