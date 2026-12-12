#!/usr/bin/env python3
"""Add missing academic SEO descriptions without replacing page bodies."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
DESCRIPTIONS = {
    "publications.md": "Scientific publications by Decky Aspandi Latif in artificial intelligence, computer vision, deep learning, human motion modelling and multimedia analysis.",
    "research/projects/_index.md": "Ongoing and completed research projects in artificial intelligence, computer vision, human-centred intelligent systems and industrial applications.",
    "teaching/_index.md": "Academic courses and educational resources in artificial intelligence, machine learning, deep learning, computer vision and computer science.",
    "curriculum-vitae.md": "Academic background, professional experience, education and qualifications of Decky Aspandi Latif, Associate Professor at Télécom SudParis.",
    "openings/_index.md": "Current research internship announcements and student research opportunities in artificial intelligence and computer vision.",
    "research-overview.md": "Research directions in human motion and behaviour modelling, 3D and 4D computer vision, and intelligent multimodal systems.",
    "research/demonstrators/_index.md": "Interactive applications and research prototypes developed through research and teaching in artificial intelligence and computer vision.",
    "supervisions/_index.md": "Current and past research supervision, internships and student projects supervised by Decky Aspandi Latif.",
    "thesis-topics/_index.md": "Prospective research topics for PhD, Master's and engineering students in artificial intelligence and computer vision.",
    "educational-resources.md": "Public lecture materials, practical exercises, demonstrations and additional learning resources organised by course.",
    "academic-services.md": "Scientific service, conference programme committees and academic reviewing activities of Decky Aspandi Latif.",
    "dissemination.md": "Scientific publications, academic presentations, open research resources and scientific service.",
    "contacts.md": "Academic contact information for Decky Aspandi Latif, Associate Professor at Télécom SudParis, France.",
    "news-and-blogs.md": "Academic news, research updates and blog posts from Decky Aspandi Latif.",
    "software-and-datasets.md": "Public research software, datasets and open research resources.",
    "talks-and-visits.md": "Academic talks, research presentations and scientific visits by Decky Aspandi Latif.",
    "teaching-overview.md": "Teaching philosophy, approach and academic teaching areas of Decky Aspandi Latif.",
    "ongoing-teaching.md": "Current academic courses in artificial intelligence, computer vision and computer science.",
    "past-teaching.md": "Previously taught university courses and academic teaching experience.",
}

def main():
    changes = {}
    for name, description in DESCRIPTIONS.items():
        path = ROOT / "content" / name
        if not path.exists():
            if name != "teaching/_index.md":
                raise SystemExit(f"Missing expected page: {path}")
            original = None
            updated = '+++\ntitle = "Teaching"\ndescription = ' + json.dumps(description, ensure_ascii=False) + '\n+++\n'
        else:
            original = path.read_text(encoding="utf-8")
            match = re.match(r"\A(\+\+\+|---)\n(.*?)\n\1(?:\n|$)", original, re.S)
            if not match:
                raise SystemExit(f"Unrecognised front matter: {path}")
            delimiter, header = match.groups()
            if name == "teaching/_index.md":
                header = re.sub(r'(?m)^title(\s*[:=]\s*)["\']?Teachings["\']?\s*$', r'title\1"Teaching"', header)
            if not re.search(r"(?m)^description\s*[:=]", header):
                separator = " = " if delimiter == "+++" else ": "
                header += "\ndescription" + separator + json.dumps(description, ensure_ascii=False)
            updated = delimiter + "\n" + header + "\n" + delimiter + "\n" + original[match.end():]
        if updated != original:
            changes[path] = updated
    # Add optional description fields to existing CMS file entries only.
    config = ROOT / "static/admin/config.yml"
    original = config.read_text(encoding="utf-8")
    lines = original.splitlines(keepends=True)
    targets = {"content/" + name for name in DESCRIPTIONS}
    for i in range(len(lines)-1, -1, -1):
        m = re.match(r"^    file: (\S+)\s*$", lines[i])
        if not m or m.group(1) not in targets:
            continue
        end = next((j for j in range(i+1, len(lines)) if re.match(r"^(?:- name:|  - label:|  format:)", lines[j])), len(lines))
        if any(re.match(r"^      name: description\s*$", line) for line in lines[i:end]):
            continue
        field = next((j for j in range(i+1,end) if lines[j].strip() == "fields:"), None)
        if field is None:
            raise SystemExit(f"Missing CMS fields for {m.group(1)}")
        lines[field+1:field+1] = ["    - label: SEO description\n", "      name: description\n", "      widget: text\n", "      required: false\n"]
    updated = "".join(lines)
    if updated != original:
        changes[config] = updated
    for path, value in changes.items():
        path.write_text(value, encoding="utf-8")
        print("Updated", path.relative_to(ROOT))
    print(f"{len(changes)} files updated. Existing descriptions preserved.")

if __name__ == "__main__":
    main()
