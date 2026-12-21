#!/usr/bin/env bash
set -euo pipefail
base=${1:?URL base}
host=${2:?Host}
request() { curl --noproxy '*' -fsS --connect-timeout 5 --max-time 20 -H "Host: $host" "$base$1"; }
health=$(request /_stcore/health)
[[ "$health" == ok ]]
html=$(request /)
grep -qi 'streamlit' <<< "$html"
echo "Shadow dashboard smoke passed"
