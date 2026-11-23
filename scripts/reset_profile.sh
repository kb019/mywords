#!/usr/bin/env bash
# Delete the voice profile that find_profile.sh picks.
#
# Usage: bash scripts/reset_profile.sh [--name NAME] [--keep-backup]
#
# Without --name it uses the default voice (voice.md). With --keep-backup the
# profile is renamed to <file>.bak next to it instead of being deleted, so it
# never looks like another voice. Ask the user before running this.

set -u

name="default"
backup=0
while [ $# -gt 0 ]; do
  case "$1" in
    --name)        name="${2:-default}"; shift 2 2>/dev/null || shift $# ;;
    --keep-backup) backup=1; shift ;;
    *)             shift ;;
  esac
done

here="$(cd "$(dirname "$0")" && pwd)"
profile="$(bash "$here/find_profile.sh" --name "$name")"

if [ "$profile" = "NONE" ]; then
  echo "NONE"
  exit 0
fi

if [ "$backup" -eq 1 ]; then
  mv -f "$profile" "$profile.bak"
  echo "Moved to $profile.bak"
else
  rm -f "$profile"
  echo "Deleted $profile"
fi
