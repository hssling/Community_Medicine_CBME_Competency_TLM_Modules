"""
Scan CM folders, extract metadata, and generate competency_index.json
"""
from __future__ import annotations

from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
RESOURCE_PATTERNS = [
    ("chapters/detailed_chapter.md", "Chapter", "chapters"),
    ("students_notes/summary.md", "Student Notes", "students"),
    ("teachers_guide/guide.md", "Teacher Guide", "teachers"),
    ("interactive_html/index.html", "Interactive", "multimedia"),
    ("presentation/slides.md", "Slides", "multimedia"),
    ("video_script/script.md", "Video Script", "multimedia"),
    ("quiz/assment_quiz.js", "Quiz", "multimedia"),
    ("dashboard/index.html", "Dashboard", "multimedia"),
]

def extract_title_summary(chapter_path: Path) -> tuple[str | None, str | None]:
    if not chapter_path.exists():
        return None, None
    lines = chapter_path.read_text(encoding="utf-8").splitlines()
    title = next((line[2:].strip() for line in lines if line.startswith("# ")), None)
    summary_lines: list[str] = []
    capture = False
    for line in lines:
        if title and line.startswith("# "):
            capture = True
            continue
        if capture:
            stripped = line.strip()
            if not stripped:
                if summary_lines:
                    break
                continue
            if stripped.startswith("**Author") or stripped.startswith("## "):
                continue
            summary_lines.append(stripped)
    summary = " ".join(summary_lines).strip()
    if summary and len(summary) > 320:
        summary = summary[:320] + "…"
    return title, summary or None

def detect_theme(title: str) -> str:
    text = (title or "").lower()
    if any(k in text for k in ["disaster", "emergency", "outbreak", "resilience"]):
        return "emergency_disaster"
    if any(k in text for k in ["vector", "surveillance", "screening", "investigation"]):
        return "epidemiology_surveillance"
    if any(k in text for k in ["health system", "policy", "planning", "programme", "program", "management"]):
        return "health_systems"
    if any(k in text for k in ["population", "public health", "determinant", "family", "demographic", "holistic"]):
        return "public_health_foundations"
    return "default"

def gather_resources(comp_dir: Path) -> list[dict[str, str]]:
    resources: list[dict[str, str]] = []
    for rel_path, label, rtype in RESOURCE_PATTERNS:
        full_path = comp_dir / rel_path
        if full_path.exists():
            resources.append({
                "label": label,
                "type": rtype,
                "url": str(full_path.as_posix()),
            })
    return resources

def main() -> None:
    competencies: list[dict[str, object]] = []
    for comp_dir in sorted(ROOT.glob("CM*")):
        if not comp_dir.is_dir():
            continue
        chapter_path = comp_dir / "chapters" / "detailed_chapter.md"
        title, summary = extract_title_summary(chapter_path)
        if not (title or summary):
            continue
        resources = gather_resources(comp_dir)
        competencies.append({
            "code": comp_dir.name,
            "title": title or comp_dir.name,
            "summary": summary or "Content will be updated soon.",
            "theme": detect_theme(title or ""),
            "resources": resources,
        })
    output_path = ROOT / "competency_index.json"
    output_path.write_text(json.dumps({"count": len(competencies), "competencies": competencies}, indent=2), encoding="utf-8")
    print(f"Generated {len(competencies)} entries in {output_path}")

if __name__ == "__main__":
    main()
