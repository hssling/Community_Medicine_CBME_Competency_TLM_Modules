# Community Medicine CBME Competency TLM Modules

This repository contains the end-to-end source for the Community Medicine CBME TLM (Teaching Learning Material) modules curated by **Dr Siddalingaiah H S, Professor, Community Medicine, Shridevi Institute of Medical Sciences and Research Hospital, Tumkur (hssling@yahoo.com | +91 89410 87719)**. It includes:

* Curated competency folders (`CMxx/`) with detailed chapters, student notes, teacher guides and interactive assets.
* Automation scripts to build the competency index (`competency_index.json`) and the standalone dashboard (`competency_dashboard.html`).
* Documentation for deployment to GitHub Pages / Google Sites and CI/CD guidance.

## Repository layout

```
CM11/                      # Individual competency folders (chapters, notes, guides, etc.)
competency_index.json      # Auto-generated JSON catalogue of all competencies
competency_dashboard.html  # Standalone HTML dashboard with embedded data + filters
docs/
  ci_cd.md                 # CI/CD guidance (GitHub Actions + Google Sites)
pipelines/                 # Theme library and helper scripts used by automation
auto_tlm_generator.py      # Other scripts (legacy)
```

## Building the dashboard locally

1. Ensure Python 3.10+ is available.
2. From repository root run:
   ```bash
   python pipelines/build_competency_index.py   # (or inline script shared in docs)
   ```
   This scans every `CM*` folder, extracts titles + summaries from `chapters/detailed_chapter.md`, and writes `competency_index.json`.
3. Open `competency_dashboard.html` and embed the JSON (already done) or host the HTML + JSON pair.
4. Preview locally by dragging `competency_dashboard.html` into a browser.

## Publishing workflow (recommended)

1. Commit updated `competency_index.json` + `competency_dashboard.html`.
2. Push to GitHub main branch.
3. GitHub Pages/Netlify deploys the static site (instructions in [docs/ci_cd.md](docs/ci_cd.md)).
4. Embed the hosted dashboard URL inside Google Sites (`Insert → Embed → URL`). All chapter/resource links remain clickable because the relative folder structure is preserved.

## CI/CD overview

The repo includes a GitHub Actions workflow (see `docs/ci_cd.md`) that:

1. Installs Python.
2. Runs the competency-index builder.
3. Uploads the generated dashboard as a build artifact and optionally deploys to GitHub Pages.

This keeps the site in sync with the markdown sources whenever new competencies or resources are added.

## Contributions & issues

* PRs should regenerate `competency_index.json` when competency folders change.
* Please follow the existing folder naming convention (`CMxxx`).
* Raise issues for missing assets or automation bugs.

---
© 2025 Dr Siddalingaiah H S. All rights reserved. Contributors must ensure materials remain aligned with NMC CBME guidelines and institutional approvals.
