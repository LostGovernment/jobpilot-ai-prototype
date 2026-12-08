"""Build the single-file prototype.

Reads src/app.html and inlines the Inter font from vendor/, so index.html
works offline and can be submitted as one file.

Usage (from the repository root):
    python src/build.py
"""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    html = (ROOT / "src" / "app.html").read_text(encoding="utf-8")
    font = ROOT / "vendor" / "fonts" / "inter-latin-wght-normal.woff2"
    marker = "__FONT_INTER__"
    if marker not in html:
        raise SystemExit(f"Marker {marker} not found in src/app.html")
    html = html.replace(marker, "data:font/woff2;base64," + base64.b64encode(font.read_bytes()).decode("ascii"))
    out = ROOT / "index.html"
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)} ({out.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
