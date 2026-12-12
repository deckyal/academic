from pathlib import Path
import shutil
p=Path(__file__).resolve().parent/'layouts/_default/baseof.html'
s=p.read_text()
needle='{{ range .children }}<a href="{{ .url | relURL }}">{{ .name }}</a>{{ end }}'
replacement='{{ range .children }}{{ if or (eq .url "/research/projects/") (eq .url "/research-projects/") }}<details class="project-submenu"><summary>{{ .name }}</summary><div class="project-submenu-links"><a href="{{ "research/projects/" | relURL }}">All Projects</a>{{ with $.Site.GetPage "/research/projects" }}{{ $pages := .RegularPages.ByWeight }}{{ range slice "Ongoing" "Completed" "Proposed" "Other" }}{{ $status := . }}{{ $group := where $pages "Params.status" $status }}{{ if eq $status "Other" }}{{ $group = where $pages "Params.status" "not in" (slice "Ongoing" "Completed" "Proposed") }}{{ end }}{{ if $group }}<span class="project-menu-label">{{ $status }} projects</span>{{ range $group }}{{ if not .Draft }}<a href="{{ .RelPermalink }}">{{ .Title }}</a>{{ end }}{{ end }}{{ end }}{{ end }}{{ end }}</div></details>{{ else }}<a href="{{ .url | relURL }}">{{ .name }}</a>{{ end }}{{ end }}'
if 'class="project-submenu"' in s:
    print('Project submenu already installed.')
    raise SystemExit(0)
if s.count(needle)!=1 or s.count('</head>')!=1:
    raise SystemExit('Template differs from V3; no changes made. Please share baseof.html.')
backup=p.with_name('baseof.html.v10-backup')
if not backup.exists(): shutil.copy2(p,backup)
p.write_text(s.replace(needle,replacement).replace('</head>', '<link rel="stylesheet" href="{{ "css/project-menu.css" | relURL }}"></head>'))
print('Project submenu installed.')
