# V14.5 — Maintenance scripts
Extract into the website repository root. Existing start/stop scripts are unchanged.
Run `chmod +x sync_website.sh publish_website.sh`.
Stop local services before syncing or publishing to avoid concurrent file changes.
- `./sync_website.sh`: requires clean main branch; fetches and fast-forwards only.
- `./publish_website.sh`: checks remote history, asks before staging all changes, committing and pushing. Review files carefully; ignored files are not added unless already tracked. Never commit secrets.
- If remote and local changes conflict, stop and reconcile manually; no automatic stash, reset or force push.
- A successful push does not guarantee successful deployment. Check GitHub Actions.
