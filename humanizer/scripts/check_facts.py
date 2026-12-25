#!/usr/bin/env python3
"""Compare a text with its edited version and list the facts that changed.

Checks numbers, links, email addresses, quotations and inline code.
It cannot judge meaning: read the text as well.

Usage: python3 check_facts.py original.txt edited.txt
Exit code: 0 when nothing changed, 1 when something did, 2 on a usage error.
"""
import re
import sys
from collections import Counter

URL = re.compile(r"https?://[^\s<>\"')\]]+")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
CODE = re.compile(r"`([^`\n]+)`")
# A quotation mark inside a word is a Hebrew acronym, so the opening mark must
# not follow a letter and the closing mark must not precede one.
QUOTE = re.compile(r"(?<!\w)[\"“„]([^\"“”„\n]*(?:(?<=\w)\"(?=\w)[^\"“”„\n]*)*)[\"”“](?!\w)")
NUMBER = re.compile(r"\d+(?:[.,:/]\d+)*%?")


def facts(text):
    """Return the facts in the text, grouped by kind."""
    found = {}
    for kind, pattern in (("link", URL), ("email", EMAIL), ("code", CODE)):
        found[kind] = Counter(m.rstrip(".,;:!?") for m in pattern.findall(text))
        # Digits inside a link or code are not separate numbers.
        text = pattern.sub(" ", text)
    found["quotation"] = Counter(m.strip() for m in QUOTE.findall(text) if m.strip())
    # 1,200 and 1200 are the same number.
    found["number"] = Counter(
        re.sub(r",(?=\d{3}(?:\D|$))", "", m) for m in NUMBER.findall(text)
    )
    return found


def read(path):
    try:
        with open(path, encoding="utf-8-sig") as handle:
            return handle.read()
    except (OSError, UnicodeDecodeError) as error:
        print(f"Cannot read {path}: {error}", file=sys.stderr)
        sys.exit(2)


def main():
    if len(sys.argv) != 3:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    before, after = facts(read(sys.argv[1])), facts(read(sys.argv[2]))
    changed = False
    for kind in before:
        for label, difference in (
            ("missing", before[kind] - after[kind]),
            ("new", after[kind] - before[kind]),
        ):
            for value, count in difference.items():
                changed = True
                times = f" (x{count})" if count > 1 else ""
                print(f"{label} {kind}: {value}{times}")
    if not changed:
        print("Numbers, links, emails, quotations and code all match.")
    sys.exit(1 if changed else 0)


if __name__ == "__main__":
    main()
