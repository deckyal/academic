#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
[[ $(git branch --show-current) == main ]] || { echo 'Switch to main first.'; exit 1; }
[[ -z $(git status --porcelain) ]] || { echo 'Local changes exist. Review git status before synchronising.'; git status --short; exit 1; }
git fetch origin main
git merge --ff-only origin/main
if [[ $(git rev-list --count origin/main..HEAD) != 0 ]]; then
    echo 'Local commits remain unpublished. Run publish_website.sh.'
else
    echo 'Website synchronised.'
fi
