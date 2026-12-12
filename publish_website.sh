#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
[[ $(git branch --show-current) == main ]] || { echo 'Switch to main first.'; exit 1; }
git fetch origin main
git merge-base --is-ancestor origin/main HEAD || { echo 'Remote changes exist. Reconcile local and remote changes before publishing.'; exit 1; }
if [[ -n $(git status --porcelain) ]]; then
    git status --short
    echo 'Review all listed changes, including new files. Do not commit credentials.'
    read -r -p 'Stage all listed changes? [y/N] ' answer
    [[ $answer == y || $answer == Y ]] || exit 0
    git add -A
    git diff --cached --stat
    git diff --cached --name-status
    read -r -p 'Commit message: ' message
    [[ -n ${message//[[:space:]]/} ]] || { echo 'Empty message; changes remain staged.'; exit 1; }
    git commit -m "$message"
fi
if [[ $(git rev-list --count origin/main..HEAD) == 0 ]]; then
    echo 'Nothing to publish.'; exit 0
fi
git log --oneline origin/main..HEAD
read -r -p 'Push these commits to GitHub? [y/N] ' answer
[[ $answer == y || $answer == Y ]] || exit 0
git push origin main
echo 'Push successful. Check GitHub Actions for deployment status.'
