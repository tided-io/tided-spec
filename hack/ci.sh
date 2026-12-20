#!/bin/sh
# Single local proof-of-record commit gate for tided-spec.
set -eu

ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
cd "$ROOT"

echo "==> [ci] 1. workflow hygiene (no hosted GitHub Actions workflows)"
if [ -d ".github/workflows" ]; then
  echo "FAIL: .github/workflows must not exist; local hack/ci.sh is the gate of record" >&2
  exit 1
fi

echo "==> [ci] 2. private-term scrub and TIDED brand gate (hack/check.sh)"
sh hack/check.sh

echo "==> [ci] 3. schema and golden fixture validation (hack/validate.py)"
python3 hack/validate.py

echo "==> [ci] 4. DCO sign-off check"
for sha in $(git rev-list HEAD); do
  if ! git show -s --format=%B "$sha" | grep -q '^Signed-off-by: '; then
    echo "FAIL: commit missing Signed-off-by trailer: $sha" >&2
    exit 1
  fi
done
echo "  all commits carry Signed-off-by trailer"

echo "==> [ci] GREEN"
