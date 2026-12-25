#!/usr/bin/env python3
"""Check that every quotation in the skill's guides is verbatim from the book source.

Covers passages in curly quotes, and the `*Quote:* "..."` entries in the book-examples files.

Usage: python3 tests/verify_quotes.py        (run from the repository root)
Exit status is non-zero if any quoted passage of 25+ characters is not found.
"""
import glob
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'systems-thinking')
SOURCE = os.path.join(ROOT, 'references', 'thinking-in-systems')
MIN_LEN = 25
EXAMPLE_QUOTE = re.compile(r'\*Quote:\* "(.*?)" \*Source:\*')


def normalise(text):
    text = re.sub(r'\[\^\d+\]', '', text)          # footnote references
    text = re.sub(r'[*_`>]', '', text)             # markdown emphasis and blockquote marks
    return re.sub(r'\s+', ' ', text).strip()


def quoted_spans(text):
    """Outermost “…” spans, so quotations containing quotations are checked whole."""
    depth, start = 0, None
    for i, ch in enumerate(text):
        if ch == '“':
            if depth == 0:
                start = i + 1
            depth += 1
        elif ch == '”' and depth:
            depth -= 1
            if depth == 0:
                yield text[start:i]


def main():
    source = normalise(' '.join(open(f, encoding='utf-8').read() for f in sorted(glob.glob(os.path.join(SOURCE, '*.md')))))
    guides = [os.path.join(ROOT, 'SKILL.md')] + sorted(glob.glob(os.path.join(ROOT, 'references', '*.md')))
    checked = missing = 0
    for path in guides:
        if not os.path.exists(path):
            continue
        text = open(path, encoding='utf-8').read()
        if os.path.basename(path).startswith('book-examples-'):
            spans = EXAMPLE_QUOTE.findall(text)   # these files mark each quotation explicitly
        else:
            spans = quoted_spans(text)
        for span in spans:
            quote = normalise(span)
            if len(quote) < MIN_LEN:
                continue
            checked += 1
            if quote not in source:
                missing += 1
                print('NOT IN SOURCE  %s\n    %s' % (os.path.relpath(path, ROOT), quote[:160]))
    print('%d quoted passages checked, %d not found in the book source' % (checked, missing))
    return 1 if missing else 0


if __name__ == '__main__':
    sys.exit(main())
