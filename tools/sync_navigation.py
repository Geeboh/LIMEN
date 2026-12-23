#!/usr/bin/env python3
"""Copy Reception's header into static facility pages, including offline paths."""
import argparse
import re
from pathlib import Path

APP = Path(__file__).resolve().parents[1] / "app"
HEADER = re.compile(r'<header class="facility-header">.*?</header>', re.S)


def local_header(template, page):
    """Resolve links relative to the page without changing the visible labels."""
    prefix = "../" * (len(page.parts) - 1)

    def link(match):
        target = match[1]
        if target == "#reception":
            target = "index.html"
        elif target.startswith("#"):
            target = "index.html" + target
        current = ' aria-current="page"' if target == page.as_posix() else ""
        return f'href="{prefix}{target}"{current}'

    return re.sub(r'href="([^"]+)"', link, template)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail instead of writing stale pages")
    args = parser.parse_args()
    home = APP / "index.html"
    template, = HEADER.findall(home.read_text(encoding="utf-8"))
    stale = []
    for path in sorted(APP.rglob("*.html")):
        if path == home:
            continue
        html = path.read_text(encoding="utf-8")
        if 'class="facility-header"' not in html and 'aria-label="Facility navigation"' not in html:
            continue
        page = path.relative_to(APP)
        if len(HEADER.findall(html)) != 1:
            raise SystemExit(f"Expected one facility header in {page}")
        updated = HEADER.sub(lambda _: local_header(template, page), html)
        if updated != html:
            if args.check:
                stale.append(str(page))
            else:
                path.write_text(updated, encoding="utf-8")
                print(f"Updated {page}")
    if stale:
        raise SystemExit(f"Run python3 tools/sync_navigation.py to update {', '.join(stale)}")


if __name__ == "__main__":
    main()
