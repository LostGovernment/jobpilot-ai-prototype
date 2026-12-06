"""Build the single-file prototype.

Reads src/app.html and inlines NES.css (core) and the two pixel fonts from vendor/,
so index.html works offline and can be submitted as one file.

Usage (from the repository root):
    python src/build.py
"""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VENDOR = ROOT / "vendor"


def data_uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def main() -> None:
    html = (ROOT / "src" / "app.html").read_text(encoding="utf-8")
    nes_css = (VENDOR / "nes.css" / "nes-core.min.css").read_text(encoding="utf-8")
    replacements = {
        "/*__NES_CSS__*/": "/* NES.css v2.3.0 core, MIT License, (c) 2018 B.C.Rikko */\n" + nes_css,
        "__FONT_PS2P__": data_uri(VENDOR / "fonts" / "press-start-2p-latin-400-normal.woff2", "font/woff2"),
        "__FONT_VT323__": data_uri(VENDOR / "fonts" / "vt323-latin-400-normal.woff2", "font/woff2"),
    }
    for marker, value in replacements.items():
        if marker not in html:
            raise SystemExit(f"Marker {marker} not found in src/app.html")
        html = html.replace(marker, value)
    out = ROOT / "index.html"
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)} ({out.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
