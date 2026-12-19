"""Gives a built site the organization's icon: add.py <site folder> <address the site is under, like /Parley/>

A page with an icon link of its own keeps it, and files the site already has are never replaced.
"""

from pathlib import Path
import re
import shutil
import sys

HERE = Path(__file__).parent
LINKS = {
    "favicon.ico": '<link rel="icon" href="{}" sizes="16x16 32x32 48x48">',
    "apple-touch-icon.png": '<link rel="apple-touch-icon" href="{}">',
}
OWN_ICON = re.compile(r"""<link\b[^>]*\brel=["']?(?:shortcut )?icon["'\s>]""", re.I)


def add(site: Path, base: str) -> tuple[int, int]:
    """Returns how many pages got the icon, and how many have their own."""
    pages = [(page, page.read_text(encoding="utf-8")) for page in sorted(site.rglob("*.html"))]
    plain = [(page, text) for page, text in pages if not OWN_ICON.search(text)]
    changed = 0
    for page, text in plain:
        links = "".join(link.format(base + name) for name, link in LINKS.items())
        text, found = re.subn(r"</head\s*>", lambda end: links + end[0], text, count=1, flags=re.I)
        if found:
            page.write_text(text, encoding="utf-8")
            changed += 1
    if changed:
        for name in LINKS:
            if not (site / name).exists():
                shutil.copy(HERE / name, site / name)
    return changed, len(pages) - len(plain)


if __name__ == "__main__":
    given, own = add(Path(sys.argv[1]), sys.argv[2])
    print(f"The organization's icon is on {given} pages; {own} have their own.")
