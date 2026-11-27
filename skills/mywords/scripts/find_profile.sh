#!/usr/bin/env bash
# Print the path of a voice profile, or NONE.
#
# The default voice is voice.md. A named voice is voice.<name>.md.
# Claude Code keeps voices in .claude/mywords, Codex in .codex/mywords.
#
# Order:
#   1. <agent folder>/mywords/<file> in the current folder or any parent folder
#   2. ~/<agent folder>/mywords/<file>
#
# Usage: bash scripts/find_profile.sh [--agent claude|codex] [--name NAME] [start_dir]
#
# Without --agent it uses Claude Code's folder only when CLAUDECODE=1 is set,
# which Claude Code does in its shell. Otherwise it stops and asks for --agent,
# so it never looks in the wrong agent's folder.

set -u

agent=""
name="default"
start="$PWD"
while [ $# -gt 0 ]; do
  case "$1" in
    --agent) agent="${2:-claude}"; shift 2 2>/dev/null || shift $# ;;
    --name)  name="${2:-default}"; shift 2 2>/dev/null || shift $# ;;
    *)       start="$1"; shift ;;
  esac
done

if [ -z "$agent" ]; then
  if [ "${CLAUDECODE:-}" = "1" ]; then
    agent="claude"
  else
    echo "Pass --agent claude or --agent codex" >&2
    exit 2
  fi
fi

case "$agent" in
  claude) base=".claude/mywords" ;;
  codex)  base=".codex/mywords" ;;
  *)      echo "Unknown agent: $agent (use claude or codex)" >&2; exit 2 ;;
esac

if [ "$name" = "default" ]; then
  file="voice.md"
else
  file="voice.$name.md"
fi
rel="$base/$file"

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
