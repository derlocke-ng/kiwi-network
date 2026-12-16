#!/usr/bin/env python3
"""Addresses of pages that are gone lead to the page that has the subject now.

    tools/redirects.py BUILD/PUBLIC        writes an index.html at every old address, in every language

A page that exists is never overwritten.
"""
import html
import os
import sys

SERVER = "server/kiwi-server/"
GONE = {  # December 2026: hand-written pages that nobody kept current, replaced by kiwi-server's own docs
    "server/fleet": SERVER + "fleet/",
    "server/machines": SERVER + "machines/",
    "server/modules": SERVER + "apps/",
    "server/operations": SERVER + "using/",
    "server/roadmap": "https://github.com/derlocke-ng/kiwi-server/blob/main/docs/ROADMAP.md",
    "server/roles": SERVER + "roles/",
    "network/dns": SERVER + "network/",
    "network/routers": SERVER + "routers/",
}
LANGUAGES = ["", "de/", "fr/", "es/", "it/", "nl/", "pl/", "pt/"]

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>This page moved</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{to}"><meta http-equiv="refresh" content="0; url={to}"></head>
<body><p>This page moved: <a href="{to}">{to}</a></p></body></html>
"""


def main(public):
    for old, new in GONE.items():
        for lang in LANGUAGES:
            path = os.path.join(public, "docs", lang + old, "index.html")
            if os.path.exists(path):
                sys.exit(f"redirects.py: {lang}{old}/ is a page")
            to = new if "://" in new else f"/docs/{lang}{new}"
            if "://" not in new and not os.path.exists(os.path.join(public, to.lstrip("/"), "index.html")):
                sys.exit(f"redirects.py: {old}/ leads to {to}, which does not exist")
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(PAGE.format(to=html.escape(to)))
    print(f"redirects.py: {len(GONE)} old addresses in {len(LANGUAGES)} languages")


if __name__ == "__main__":
    main(sys.argv[1])
