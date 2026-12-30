#!/bin/bash
# upload.sh <finished video> <name.mp4>: put one video on the claude/finished-videos branch, print its link, compare it.
# Stops at the first problem, and only ever adds a commit (never pushes an empty value, which would delete the branch).
set -euo pipefail
F=$1; N=$2; BR=claude/finished-videos; REPO=z4tt55kgg6-svg/town-story-engine
[ -s "$F" ]; [[ $N == *.mp4 ]]
git fetch -q fork $BR; P=$(git rev-parse FETCH_HEAD); B=$(git hash-object -w "$F")
T=$( { git ls-tree "$P" | grep -v "$(printf '\t')$N\$" || true; printf '100644 blob %s\t%s\n' "$B" "$N"; } | git mktree)
C=$(printf 'Add finished video: %s\n\n%s\n' "${N%.mp4}" "${TRAILERS:-}" | git commit-tree "$T" -p "$P")
[ ${#C} -eq 40 ]
git push -q fork "$C:refs/heads/$BR"
U=https://raw.githubusercontent.com/$REPO/$C/$N; echo "$U"
[ "$(sha256sum < "$F")" = "$(curl -sfL "$U" | sha256sum)" ] && echo "same file: ok"
