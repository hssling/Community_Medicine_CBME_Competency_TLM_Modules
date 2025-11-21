# CI/CD & Publishing Guide

This document outlines how to automate the Community Medicine CBME dashboard build and publish it to GitHub Pages (or any static host) so that Google Sites can simply embed the hosted page.

## 1. Prerequisites

* GitHub repository: `https://github.com/hssling/Community_Medicine_CBME_Competency_TLM_Modules`
* Python 3.10+
* GitHub Pages (or Netlify/Vercel) enabled for the repository

## 2. Build script

Use the inline Python helper (already baked into the workflow) or save it as `pipelines/build_competency_index.py`:

```python
"""
Scan CM folders, extract chapter metadata, write competency_index.json
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
RESOURCE_PATTERNS = [
    ("chapters/detailed_chapter.md", "Chapter", "chapters"),
    ("students_notes/summary.md", "Student Notes", "students"),
    ("teachers_guide/guide.md", "Teacher Guide", "teachers"),
    ("interactive_html/index.html", "Interactive", "multimedia"),
]

def extract(chapter_path: Path):
    if not chapter_path.exists():
        return None, None
    title, summary_lines = None, []
    lines = chapter_path.read_text(encoding="utf-8").splitlines()
    for line in lines:
        if line.startswith("# "):
            title = line[2:].strip()
            break
    capture = False
    for line in lines:
        if title and line.startswith("# "):
            capture = True
            continue
        if capture:
            stripped = line.strip()
            if not stripped and summary_lines:
                break
            if stripped.startswith("**Author") or stripped.startswith("## "):
                continue
            summary_lines.append(stripped)
    summary = " ".join(summary_lines).strip()
    if summary and len(summary) > 320:
        summary = summary[:320] + "…"
    return title, summary or None

def detect_theme(title: str):
    title = (title or "").lower()
    if any(k in title for k in ["disaster", "emergency", "outbreak"]):
        return "emergency_disaster"
    if any(k in title for k in ["vector", "surveillance", "screening", "investigation"]):
        return "epidemiology_surveillance"
    if any(k in title for k in ["health system", "policy", "planning", "programme", "program", "management"]):
        return "health_systems"
    if any(k in title for k in ["population", "public health", "determinant", "family", "demographic", "holistic"]):
        return "public_health_foundations"
    return "default"

competencies = []
for comp_dir in sorted(ROOT.glob("CM*")):
    if not comp_dir.is_dir():
        continue
    chapter_path = comp_dir / "chapters" / "detailed_chapter.md"
    title, summary = extract(chapter_path)
    if not (title or summary):
        continue
    resources = []
    for rel_path, label, rtype in RESOURCE_PATTERNS:
        full_path = comp_dir / rel_path
        if full_path.exists():
            resources.append({"label": label, "type": rtype, "url": str(full_path.as_posix())})
    competencies.append({
        "code": comp_dir.name,
        "title": title or comp_dir.name,
        "summary": summary or "Content will be updated soon.",
        "theme": detect_theme(title),
        "resources": resources,
    })

output = ROOT / "competency_index.json"
output.write_text(json.dumps({"count": len(competencies), "competencies": competencies}, indent=2), encoding="utf-8")
print(f"Generated {len(competencies)} entries in {output}")
```

## 3. GitHub Actions workflow

Create `.github/workflows/build-dashboard.yml`:

```yaml
name: Build dashboard

on:
  push:
    branches: ["main"]
  workflow_dispatch:

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Generate competency index
        run: python pipelines/build_competency_index.py

      - name: Embed JSON into dashboard
        run: python pipelines/embed_competency_data.py
        # embed_competency_data.py copies JSON into the <script id="competencyData"> tag

      - name: Upload artifact (optional)
        uses: actions/upload-artifact@v4
        with:
          name: dashboard
          path: |
            competency_dashboard.html
            competency_index.json

      # Optional GitHub Pages deploy
      # - name: Deploy to GitHub Pages
      #   uses: peaceiris/actions-gh-pages@v3
      #   with:
      #     github_token: ${{ secrets.GITHUB_TOKEN }}
      #     publish_dir: .
      #     publish_branch: gh-pages
      #     force_orphan: true
```

## 4. Deploy to GitHub Pages

1. Enable GitHub Pages in repo settings (source = `gh-pages` branch or GitHub Actions).  
2. After the workflow pushes to `gh-pages`, GitHub serves `https://hssling.github.io/Community_Medicine_CBME_Competency_TLM_Modules/competency_dashboard.html`.
3. Copy this URL for embedding in Google Sites.

## 5. Embed in Google Sites

1. Google Sites → `Insert` → `Embed`.  
2. Paste the GitHub Pages URL.  
3. Resize the embed window for best view. All chapter/resource links open in new tabs referencing the same GitHub Pages host.

## 6. Manual publish instructions

When working locally:

```bash
python pipelines/build_competency_index.py
python pipelines/embed_competency_data.py   # updates competency_dashboard.html
git add competency_index.json competency_dashboard.html
git commit -m "chore: rebuild dashboard"
git push origin main
```

Then run `npm install -g serve` (or double-click the HTML) to preview before pushing.

---
*Last updated: 21 Nov 2025*
