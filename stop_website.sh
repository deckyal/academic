#!/usr/bin/env bash
set -euo pipefail
f="$HOME/.config/hugo-academic/launcher.pid"
[[ -f "$f" ]] || { echo 'No V12 launcher recorded.'; exit 0; }
read -r pid < "$f"
[[ "$pid" =~ ^[0-9]+$ ]] && [[ "$(ps -p "$pid" -o args=)" == *start_website.sh* ]] || { echo 'Stale launcher PID; inspect manually.'; exit 1; }
kill -TERM "$pid"
