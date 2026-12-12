#!/usr/bin/env bash
set -euo pipefail
htpasswd -B "$HOME/.config/hugo-academic/htpasswd" admin
