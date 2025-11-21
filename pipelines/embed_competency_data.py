"""
Embed competency_index.json into competency_dashboard.html as a JSON script block.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML_PATH = ROOT / "competency_dashboard.html"
JSON_PATH = ROOT / "competency_index.json"
SCRIPT_ID = '    <script id="competencyData" type="application/json">'

def main() -> None:
    if not HTML_PATH.exists():
        raise SystemExit(f"Missing {HTML_PATH}")
    if not JSON_PATH.exists():
        raise SystemExit(f"Missing {JSON_PATH}")

    html = HTML_PATH.read_text(encoding="utf-8")
    json_payload = JSON_PATH.read_text(encoding="utf-8").strip()

    if SCRIPT_ID in html:
        start_index = html.index(SCRIPT_ID) + len(SCRIPT_ID)
        end_index = html.index("</script>", start_index)
        new_html = html[:start_index] + json_payload + html[end_index:]
    else:
        insertion = f"</footer>\n\n{SCRIPT_ID}{json_payload}</script>"
        new_html = html.replace("</footer>", insertion, 1)

    HTML_PATH.write_text(new_html, encoding="utf-8")
    print(f"Embedded {JSON_PATH.name} into {HTML_PATH.name}")

if __name__ == "__main__":
    main()
