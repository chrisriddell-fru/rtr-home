#!/usr/bin/env python3
"""Turn a SingleFile capture of a Room to Read page into a demo page.

1. Replaces each rendered Fundraise Up Element iframe (class fun-element-*, id X…) with the hidden
   anchor Fundraise Up renders it from: <a href="#XXXXXXXX" style="display:none"></a>.
2. Runs the clone-demo skill's prep_demo.py: `clean` (SingleFile/browser artifacts, CSP meta) and
   `inject` (Fundraise Up loader in TEST mode for the given account).

Usage: python3 scripts/prep-capture.py <singlefile.html> <out.html> [--org-code ASCUTZCB]
"""
import argparse
import pathlib
import re
import shutil
import subprocess
import sys

PREP = pathlib.Path.home() / '.claude/skills/clone-demo/scripts/prep_demo.py'
IFRAME_RE = re.compile(r'<iframe\b(?=[^>]*\bclass=["\']?[^>]*fun-element-)[^>]*>.*?</iframe>', re.I | re.S)
ID_RE = re.compile(r'\bid=["\']?(X[A-Z]{7})\b')
KIND_RE = re.compile(r'fun-element-([A-Za-z]+)')


def swap_iframes(html):
    found = []

    def repl(m):
        head = m.group(0)[:m.group(0).find('>') + 1]
        el = ID_RE.search(head)
        if not el:
            raise SystemExit('Fundraise Up iframe without an X… id: ' + head[:200])
        kind = KIND_RE.search(head)
        found.append((el.group(1), kind.group(1) if kind else '?'))
        return '<a href="#%s" style="display:none"></a>' % el.group(1)

    return IFRAME_RE.sub(repl, html), found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src')
    ap.add_argument('out')
    ap.add_argument('--org-code', default='ASCUTZCB')
    a = ap.parse_args()

    html = pathlib.Path(a.src).read_text(encoding='utf-8')
    html, found = swap_iframes(html)
    # Browser-extension artifacts (Cassidy AI sidebar) that SingleFile captured.
    for pat in (r'<style id=["\']?cassidy_styles_tag["\']?>.*?</style>',
                r'<div id=["\']?__cassidy_shadow_root["\']?>.*?</cassidy-sidebar></template></div>'):
        html, n = re.subn(pat, '', html, flags=re.S)
        if n:
            print(f'✓ Removed {n} Cassidy extension block(s)')
    for el, kind in found:
        print(f'✓ Element iframe {el} ({kind}) → hidden anchor')
    pathlib.Path(a.out).write_text(html, encoding='utf-8')

    for cmd in (['clean', a.out], ['inject', a.out, '--org-code', a.org_code]):
        subprocess.run([sys.executable, str(PREP), *cmd], check=True)


if __name__ == '__main__':
    main()
