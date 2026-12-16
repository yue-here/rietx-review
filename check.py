"""Hold every review page to its folder.  Standard library only: python3 check.py

A page opens with "## What to decide", or with "## No open question" when its
questions are already ruled.  It embeds every PNG in its folder, and every
picture it embeds exists.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

HEADINGS = ("## What to decide", "## No open question")
EMBED = re.compile(
    r"""<img\b[^>]*?\ssrc\s*=\s*["']([^"']+)["']"""
    r"""|!\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+(?:"[^"]*"|'[^']*'))?\s*\)""",
    re.IGNORECASE)
# GitHub draws neither a comment nor a fenced block, so a picture in one is not shown.
UNDRAWN = re.compile(r"<!--.*?-->|^```.*?^```", re.DOTALL | re.MULTILINE)


def gaps(folder: Path, root: Path) -> list[str]:
    def name(p: Path) -> str:
        return p.relative_to(root).as_posix()

    pages = sorted(folder.rglob("README.md"))
    out = [] if pages else [f"{folder.name} has no README.md"]
    shown: set[Path] = set()
    for page in pages:
        drawn = UNDRAWN.sub("", page.read_text(encoding="utf-8"))
        first = next((line.rstrip() for line in drawn.splitlines()
                      if line.startswith("## ")), None)
        if first not in HEADINGS:
            out.append(f"{name(page)} opens with {first or 'no ## heading'}")
        for a, b in EMBED.findall(drawn):
            src = a or b
            if src.startswith(("http://", "https://", "//", "data:")):
                continue
            # GitHub drops a query and a fragment, decodes %20, and reads a
            # leading / from the repository root.
            rel = unquote(re.split(r"[?#]", src, maxsplit=1)[0])
            path = (root / rel.lstrip("/") if rel.startswith("/") else page.parent / rel).resolve()
            if path.is_file():
                shown.add(path)
            else:
                out.append(f"{name(page)} embeds {src}, which is not there")
    out += [f"{name(p)} is not embedded on a page" for p in sorted(folder.rglob("*"))
            if p.suffix.lower() == ".png" and p.resolve() not in shown]
    return out


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    found = [g for d in sorted(root.iterdir()) if d.is_dir() and not d.name.startswith(".")
             for g in gaps(d, root)]
    print("\n".join(found) or "every page shows every picture")
    sys.exit(bool(found))
