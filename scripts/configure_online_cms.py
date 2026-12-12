from pathlib import Path

# Derive production configuration from the shared local configuration.
source = Path("static/admin/config.yml").read_text(encoding="utf-8")
local = "local_backend:\n  url: http://localhost:8000/api/v1\n"
branch = "  branch: main\n"
if source.count(local) != 1 or source.count(branch) != 1:
    raise SystemExit("Unexpected CMS configuration; review before publishing.")
source = source.replace(local, "", 1).replace(branch, branch + "  base_url: https://academic-cms-auth.decky-aspandi-latif.workers.dev\n  auth_endpoint: auth\n", 1)
source = source.replace("repo: deckyal/deckyal.github.io", "repo: deckyal/academic", 1)
source = source.replace("public_folder: /uploads", "public_folder: /academic/uploads", 1)
Path("public/admin/config.yml").write_text(source, encoding="utf-8")
