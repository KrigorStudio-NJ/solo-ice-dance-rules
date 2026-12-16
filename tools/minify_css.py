"""Minify assets/rules-hub.css -> assets/rules-hub.min.css (no dependencies).

Usage: python3 tools/minify_css.py
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "rules-hub.css"
OUT = ROOT / "assets" / "rules-hub.min.css"


def minify(css: str) -> str:
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)   # comments
    css = re.sub(r"\s+", " ", css)                     # collapse whitespace
    css = re.sub(r"\s*([{};,>])\s*", r"\1", css)        # around punctuation
    # Only the space AFTER a colon is safe to drop. A space BEFORE a colon can be a
    # descendant combinator (".a :where(th)", ".b :not(.c)"); removing it changes the selector.
    css = re.sub(r":\s+", ":", css)
    return css.strip()


if __name__ == "__main__":
    OUT.write_text(minify(SRC.read_text(encoding="utf-8")), encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}: {OUT.stat().st_size} bytes")
