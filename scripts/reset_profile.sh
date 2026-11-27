#!/usr/bin/env bash
# Delete the voice profile that find_profile.sh picks.
#
# Usage: bash scripts/reset_profile.sh [--keep-backup]
#
# With --keep-backup the profile is renamed to voice.backup.md next to it
# instead of being deleted. Ask the user before running this.

set -u

here="$(cd "$(dirname "$0")" && pwd)"
profile="$(bash "$here/find_profile.sh")"

if [ "$profile" = "NONE" ]; then
  echo "NONE"
  exit 0
fi

if [ "${1:-}" = "--keep-backup" ]; then
  mv -f "$profile" "$(dirname "$profile")/voice.backup.md"
  echo "Moved to $(dirname "$profile")/voice.backup.md"
else
  rm -f "$profile"
  echo "Deleted $profile"
fi
