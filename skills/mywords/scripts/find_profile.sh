#!/usr/bin/env bash
# Print the path of a voice profile, or NONE.
#
# The default voice is voice.md. A named voice is voice.<name>.md.
#
# Order:
#   1. .claude/mywords/<file> in the current folder or any parent folder
#   2. ~/.claude/mywords/<file>
#
# Usage: bash scripts/find_profile.sh [--name NAME] [start_dir]

set -u

name="default"
if [ "${1:-}" = "--name" ]; then
  name="${2:-default}"
  shift 2 2>/dev/null || shift $#
fi

start="${1:-$PWD}"

if [ "$name" = "default" ]; then
  file="voice.md"
else
  file="voice.$name.md"
fi
rel=".claude/mywords/$file"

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
