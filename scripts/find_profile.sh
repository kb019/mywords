#!/usr/bin/env bash
# Print the path of the voice profile to use, or NONE.
#
# Order:
#   1. .claude/humanify/voice.md in the current folder or any parent folder
#   2. ~/.claude/humanify/voice.md
#
# Usage: bash scripts/find_profile.sh [start_dir]

set -u

start="${1:-$PWD}"
rel=".claude/humanify/voice.md"
