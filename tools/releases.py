#!/usr/bin/env python3
"""Put each repository's newest release tag into the site: every `data-release="REPO"` in the given HTML files.

    tools/releases.py build/public/index.html [MORE.html…]

CI runs it on every deploy and once a day, so no version on the site is typed by hand or older than a day. When GitHub
does not answer, the last known tag stands there: from releases.json, or from the newer list the last build kept in
.cache/releases.json (pages.yml keeps that folder between builds). A repository without either keeps the words that
stand in the page. None of this fails the build."""
import html
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("pull_docs", os.path.join(HERE, "pull-docs.py"))
pull_docs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pull_docs)

KNOWN = os.path.join(HERE, "..", "releases.json")
KEPT = os.path.join(HERE, "..", ".cache", "releases.json")
TAGS = {}


def number(tag):
    m = pull_docs.RELEASE.match(str(tag))
    return tuple(int(x) for x in m.groups()) if m else None


def last_known():
    """{repository: tag}: the newer one of the two lists; a list that cannot be read counts as empty."""
    out = {}
    for path in (KNOWN, KEPT):
        try:
            with open(path, encoding="utf-8") as f:
                got = json.load(f)
        except (OSError, ValueError):
            continue
        for repo, tag in got.items() if isinstance(got, dict) else ():
            if number(tag) and number(tag) > (number(out.get(repo)) or ()):
                out[repo] = tag
    return out


def newest(repo, known):
    """The repository's newest release tag, else the last known one, else None. Each repository is asked once."""
    if repo not in TAGS:
        try:
            TAGS[repo] = pull_docs.latest_release("https://github.com/derlocke-ng/%s" % repo) or known.get(repo)
        except Exception as e:  # noqa: BLE001 - the page goes online all the same
            TAGS[repo] = known.get(repo)
            print("%s: no answer (%s), %s" % (repo, str(e).splitlines()[0][:120], TAGS[repo] or "none known"), file=sys.stderr)
    return TAGS[repo]


def fill(path, known):
    with open(path, encoding="utf-8") as f:
        page = f.read()

    def filled(m):
        tag = newest(m.group(2), known)
        return m.group(1) + (html.escape(tag) if tag else m.group(3)) + "</span>"
    page = re.sub(r'(data-release="([A-Za-z0-9._-]+)">)(.*?)</span>', filled, page, flags=re.S)
    with open(path, "w", encoding="utf-8") as f:
        f.write(page)


def main(paths):
    known = last_known()
    for path in paths:
        fill(path, known)
    print(", ".join("%s %s" % (repo, tag or "?") for repo, tag in sorted(TAGS.items())))
    try:
        os.makedirs(os.path.dirname(KEPT), exist_ok=True)
        with open(KEPT, "w", encoding="utf-8") as f:
            json.dump(dict(known, **{repo: tag for repo, tag in TAGS.items() if tag}), f, indent=1, sort_keys=True)
    except OSError as e:
        print("the list of releases was not kept: %s" % e, file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1:])
