#!/usr/bin/env python3
"""Put each repository's newest release tag into the homepage: every `data-release="REPO"` in the given HTML files.

    tools/releases.py build/public/index.html [MORE.html…]

CI runs it on every deploy and once a day, so the versions on the start page are never older than a day. A repository
that does not answer keeps the words that stand there ("newest release")."""
import html
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("pull_docs", os.path.join(HERE, "pull-docs.py"))
pull_docs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pull_docs)


TAGS = {}


def main(path):
    with open(path, encoding="utf-8") as f:
        page = f.read()

    def filled(m):
        try:
            tag = TAGS.get(m.group(2)) or pull_docs.latest_release("https://github.com/derlocke-ng/%s" % m.group(2))
            TAGS[m.group(2)] = tag
        except Exception as e:  # noqa: BLE001 - the page goes online all the same
            print("%s: %s" % (m.group(2), e), file=sys.stderr)
            tag = None
        return m.group(1) + (html.escape(tag) if tag else m.group(3)) + "</span>"
    page = re.sub(r'(data-release="([A-Za-z0-9._-]+)">)(.*?)</span>', filled, page, flags=re.S)
    with open(path, "w", encoding="utf-8") as f:
        f.write(page)
    print("%s: %s" % (path, ", ".join(re.findall(r'data-release="[^"]+">([^<]*)<', page))))


if __name__ == "__main__":
    for one in sys.argv[1:]:
        main(one)
