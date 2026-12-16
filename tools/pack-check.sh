#!/bin/bash
# Packs the site for tools/check.py (run on Max's Mac, in the repo).
#   bash tools/pack-check.sh          compare the working tree with the last commit (HEAD)
#   bash tools/pack-check.sh <ref>    compare the working tree with another commit
# Writes _scratch/check/: after.tar (every file that would be pushed),
# before-changed.tar (the <ref> copies of changed or deleted files), added.txt.
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
REF="${1:-HEAD}"
OUT=_scratch/check
mkdir -p "$OUT"   # every file below is overwritten, not deleted first (Claude's shell can't delete)

# Everything a push would carry: tracked files plus new files git doesn't ignore.
git ls-files -co --exclude-standard -z | while IFS= read -r -d '' f; do [ -e "$f" ] && printf '%s\0' "$f"; done \
  | tar --null -T - -cf "$OUT/after.tar"

# Files that differ from <ref> (modified or deleted), and files new since <ref>.
git diff --name-only "$REF" > "$OUT/changed.txt"
{ git ls-files -o --exclude-standard; git diff --name-only --diff-filter=A "$REF"; } | sort -u > "$OUT/added.txt"
grep -vxF -f "$OUT/added.txt" "$OUT/changed.txt" > "$OUT/changed-old.txt" || true
if [ -s "$OUT/changed-old.txt" ]; then
  tr '\n' '\0' < "$OUT/changed-old.txt" | xargs -0 git archive "$REF" -o "$OUT/before-changed.tar" --
else
  tar -cf "$OUT/before-changed.tar" -T /dev/null
fi
git rev-parse --short "$REF" > "$OUT/ref.txt"
echo "ref $(cat $OUT/ref.txt); changed $(wc -l < $OUT/changed.txt | tr -d ' '); new $(wc -l < $OUT/added.txt | tr -d ' ')"
ls -l "$OUT"/*.tar | awk '{print $5, $9}'
