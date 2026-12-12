#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
test -f hugo.toml && test -f static/admin/config.yml || { echo 'Extract into the Hugo project root.'; exit 1; }
sudo apt install nginx apache2-utils
mkdir -p "$HOME/.config/hugo-academic"
chmod 700 "$HOME/.config/hugo-academic"
if [[ ! -f "$HOME/.config/hugo-academic/htpasswd" ]]; then
  (umask 077; htpasswd -cB "$HOME/.config/hugo-academic/htpasswd" admin)
fi
python3 - <<'PY'
from pathlib import Path
import re, shutil
p=Path('static/admin/config.yml'); s=p.read_text()
new='local_backend:\n  url: http://localhost:8000/api/v1'
if new not in s:
    s2,n=re.subn(r'^local_backend: true\s*$',new,s,flags=re.M)
    if n!=1: raise SystemExit('Unexpected local_backend configuration; no CMS changes made.')
    b=Path('v12-backup/static/admin/config.yml'); b.parent.mkdir(parents=True,exist_ok=True)
    if not b.exists(): shutil.copy2(p,b)
    p.write_text(s2)
PY
chmod +x start_website.sh stop_website.sh change_password.sh
printf '\nInstallation complete. Run ./start_website.sh\n'
