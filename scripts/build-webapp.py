#!/usr/bin/env python3
"""Generate the self-contained study webapp: webapp/index.html.

Inlines question-bank/master.json (the bank), cheatsheet.md, and
confusable-pairs.md into webapp/template.html so the result is a single
file that opens offline via file:// with no fetch/CORS or setup.

Run after editing the bank, the template, or those reference files:

    python3 scripts/build-webapp.py

The generated webapp/index.html is committed (grab-and-go). validate-bank.py
asserts its embedded bank matches question-bank/master.json, so regenerate if
they drift.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "webapp", "template.html")
OUT = os.path.join(ROOT, "webapp", "index.html")
BANK = os.path.join(ROOT, "question-bank", "master.json")

def read(p):
    with open(p, encoding="utf-8") as fh:
        return fh.read()

def main():
    bank = json.loads(read(BANK))
    tpl = read(TEMPLATE)
    repl = {
        "__BANK_JSON__": json.dumps(bank, ensure_ascii=False),
        "__CHEATSHEET_JSON__": json.dumps(read(os.path.join(ROOT, "cheatsheet.md")), ensure_ascii=False),
        "__CONFUSABLE_JSON__": json.dumps(read(os.path.join(ROOT, "confusable-pairs.md")), ensure_ascii=False),
    }
    for k, v in repl.items():
        if k not in tpl:
            print(f"FAIL: placeholder {k} not found in template"); return 1
        # Escape "</" so a literal "</script>" in any source content can't
        # terminate the <script> block early. "\/" is a valid JSON/JS escape for "/".
        v = v.replace("</", "<\\/")
        tpl = tpl.replace(k, v)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(tpl)
    kb = os.path.getsize(OUT) / 1024
    print(f"Wrote {OUT} ({kb:.0f} KB) — {len(bank['questions'])} questions embedded.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
