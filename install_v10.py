from pathlib import Path
import json, shutil
root=Path(__file__).resolve().parent
old=root/'content/research-projects.md'
if old.exists():
    backup=root/'backups-v10'; backup.mkdir(exist_ok=True)
    target=backup/'research-projects.md'
    if target.exists(): raise SystemExit('Backup already exists; move old page manually.')
    shutil.move(str(old),str(target))
f=root/'data/navigation.json'
data=json.loads(f.read_text())
for item in data:
    for child in item.get('children',[]):
        if child.get('url')=='/research-projects/': child['url']='/research/projects/'
f.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print('Project migration complete.')
