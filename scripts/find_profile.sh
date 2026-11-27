#!/usr/bin/env bash
# Print the path of the voice profile to use, or NONE.
#
# Order:
#   1. .claude/own-voice/voice.md in the current folder or any parent folder
#   2. ~/.claude/own-voice/voice.md
#
# Usage: bash scripts/find_profile.sh [start_dir]

set -u

start="${1:-$PWD}"
rel=".claude/own-voice/voice.md"

dir="$(cd "$start" 2>/dev/null && pwd)" || dir=""

while [ -n "$dir" ]; do
  if [ -f "$dir/$rel" ]; then
    echo "$dir/$rel"
    exit 0
  fi
  parent="$(dirname "$dir")"
  [ "$parent" = "$dir" ] && break
  dir="$parent"
done

if [ -f "$HOME/$rel" ]; then
  echo "$HOME/$rel"
  exit 0
fi

echo "NONE"
