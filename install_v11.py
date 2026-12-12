from pathlib import Path
import re, json, shutil
root=Path(__file__).resolve().parent
nav=root/'layouts/_default/baseof.html'; cfg=root/'static/admin/config.yml'
s=nav.read_text(); c=cfg.read_text()
if 'class="teaching-submenu"' in s or 'name: teaching_courses' in c: raise SystemExit('V11 already installed or partially installed; inspect before rerunning.')
needle='<a href="{{ .url | relURL }}">{{ .name }}</a>'
# Replace only the child fallback, not the top-level link.
start=s.index('{{ range .children }}'); end=s.index('</div></details>',start) if 'class="project-submenu"' not in s else s.index('</div></details>',s.index('</div></details>',start)+len('</div></details>'))
segment=s[start:end]; pos=segment.rfind(needle)
if pos<0: raise SystemExit('Unknown navigation template; no changes made.')
sub='''{{ if or (eq .url "/ongoing-teaching/") (eq .url "/past-teaching/") }}<details class="teaching-submenu project-submenu"><summary>{{ .name }}</summary><div class="project-submenu-links"><a href="{{ .url | relURL }}">All {{ .name }}</a>{{ $status := "Ongoing" }}{{ if eq .url "/past-teaching/" }}{{ $status = "Past" }}{{ end }}{{ with $.Site.GetPage "/teaching" }}{{ range where .RegularPages.ByTitle "Params.status" $status }}{{ if not .Draft }}<a href="{{ .RelPermalink }}">{{ .Title }}</a>{{ end }}{{ end }}{{ end }}</div></details>{{ else }}'''+needle+'{{ end }}'
s=s[:start]+segment[:pos]+sub+segment[pos+len(needle):]+s[end:]
if 'css/project-menu.css' not in s: s=s.replace('</head>','<link rel="stylesheet" href="{{ "css/teaching-menu.css" | relURL }}"></head>')
# Parse existing teaching lists, retaining original files as backups.
rows=[]; changes={}
for status,filename in [('Ongoing','ongoing-teaching.md'),('Past','past-teaching.md')]:
 p=root/'content'/filename; raw=p.read_text(); parts=raw.split('+++',2)
 if len(parts)!=3: raise SystemExit('Unexpected front matter in '+filename)
 body=parts[2]; institution=''; found=[]
 for line in body.splitlines():
  line=line.strip()
  if line.startswith('<h3>'): institution=re.sub('<[^>]+>','',line).rstrip(':'); continue
  if line.startswith('<li>'): entry=re.sub('<[^>]+>','',line)
  elif line.startswith('•'): entry=line[1:].strip()
  elif line and not line.startswith('<'): institution=line; continue
  else: continue
  title=re.split(r'\s+-\s+|, Teaching Fellow',entry,maxsplit=1)[0].strip(); slug=re.sub('[^a-z0-9]+','-',title.lower()).strip('-')
  if any(r[0]==slug for r in rows): slug+='-'+status.lower()
  if any(r[0]==slug for r in rows): raise SystemExit('Duplicate course slug: '+slug)
  rows.append((slug,title,status,institution,entry)); found.append(entry)
 if not found: raise SystemExit('No courses parsed from '+filename+'; no changes made.')
 changes[p]=parts[0]+'+++'+parts[1]+'layout = "teaching-list"\n+++\n\n'
for slug,*_ in rows:
 if (root/'content/teaching'/f'{slug}.md').exists(): raise SystemExit('Course already exists: '+slug)
backup=root/'v11-backup'; backup.mkdir(exist_ok=False)
for p in [nav,cfg,*changes]:
 dest=backup/p.relative_to(root); dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(p,dest)
for p,val in changes.items(): p.write_text(val)
nav.write_text(s); cfg.write_text(c.rstrip()+'\n'+(root/'v11-course-collection.yml').read_text())
folder=root/'content/teaching'; folder.mkdir(exist_ok=True)
for slug,title,status,inst,entry in rows:
 (folder/f'{slug}.md').write_text('+++\n'+''.join(k+' = '+json.dumps(v,ensure_ascii=False)+'\n' for k,v in [('title',title),('type','course'),('status',status),('institution',inst),('description',entry)])+'+++\n\n'+entry+'\n')
print(f'Created {len(rows)} course pages. Backups: {backup}')
