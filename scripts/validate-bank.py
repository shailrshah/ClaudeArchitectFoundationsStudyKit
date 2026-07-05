#!/usr/bin/env python3
"""Validate question-bank/master.json and the webapp's embedded bank.

Run before committing changes to the bank or the study files:

    python3 scripts/validate-bank.py

Checks (exit 1 on any failure):
  1. master.json is valid JSON with meta + questions, and meta.total matches.
  2. Every question has the required fields, 4 options (no 'A)'/'B)' prefixes),
     an answer index 0-3, a 4-entry distractorRationale with "correct" at the
     answer index, a non-empty concept, domain 1-5, and one of the 6 canonical
     scenarios. Ids are unique.
  3. Webapp sync: the bank embedded in webapp/index.html matches master.json
     (run scripts/build-webapp.py to regenerate if it drifts).
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANK = os.path.join(ROOT, "question-bank", "master.json")
SCENARIOS = {
    "Customer Support Resolution Agent", "Code Generation with Claude Code",
    "Multi-Agent Research System", "Developer Productivity with Claude",
    "Claude Code for Continuous Integration", "Structured Data Extraction",
}
REQUIRED = ["id", "domain", "domainName", "scenario", "difficulty", "concept",
            "stem", "options", "answer", "explanation", "distractorRationale", "ref"]
PREFIX = re.compile(r"^\s*[A-Da-d][\)\.]\s")

def main():
    errors, warnings = [], []

    # ---- bank ----
    try:
        with open(BANK, encoding="utf-8") as fh:
            doc = json.load(fh)
    except Exception as e:
        print(f"FAIL: cannot parse {BANK}: {e}")
        return 1
    qs = doc.get("questions", [])
    meta = doc.get("meta", {})
    if meta.get("total") != len(qs):
        errors.append(f"meta.total ({meta.get('total')}) != questions ({len(qs)})")

    seen = set()
    for q in qs:
        qid = q.get("id", "<no-id>")
        for k in REQUIRED:
            if k not in q or q[k] in (None, ""):
                errors.append(f"{qid}: missing/empty '{k}'")
        if qid in seen:
            errors.append(f"duplicate id {qid}")
        seen.add(qid)
        opts = q.get("options", [])
        if not isinstance(opts, list) or len(opts) != 4:
            errors.append(f"{qid}: options must have exactly 4 entries")
        else:
            for o in opts:
                if PREFIX.match(str(o)):
                    errors.append(f"{qid}: option has a letter prefix: {o[:25]!r}")
        a = q.get("answer")
        if not isinstance(a, int) or not 0 <= a <= 3:
            errors.append(f"{qid}: answer must be an int 0-3 (got {a!r})")
        dr = q.get("distractorRationale", [])
        if not isinstance(dr, list) or len(dr) != 4:
            errors.append(f"{qid}: distractorRationale must have 4 entries")
        elif isinstance(a, int) and 0 <= a <= 3 and str(dr[a]).strip().lower() != "correct":
            errors.append(f"{qid}: distractorRationale[{a}] must be 'correct'")
        if q.get("domain") not in (1, 2, 3, 4, 5):
            errors.append(f"{qid}: domain must be 1-5 (got {q.get('domain')!r})")
        if q.get("scenario") not in SCENARIOS:
            errors.append(f"{qid}: scenario not canonical: {q.get('scenario')!r}")

    # ---- webapp embedded-bank sync ----
    webapp = os.path.join(ROOT, "webapp", "index.html")
    if os.path.exists(webapp):
        import re as _re
        html = open(webapp, encoding="utf-8").read()
        m = _re.search(r"const BANK\s*=\s*(\{.*?\});", html, _re.DOTALL)
        if not m:
            errors.append("webapp/index.html: could not find embedded 'const BANK = {...}'")
        else:
            try:
                embedded = json.loads(m.group(1))
                if embedded.get("questions") != qs:
                    errors.append("webapp/index.html embedded bank is out of sync with master.json "
                                  "(run scripts/build-webapp.py)")
            except Exception as e:
                errors.append(f"webapp/index.html: embedded BANK not valid JSON: {e}")

    # ---- report ----
    if warnings:
        print("WARNINGS:")
        for w in warnings:
            print("  -", w)
    if errors:
        print(f"\nVALIDATION FAILED — {len(errors)} error(s):")
        for e in errors:
            print("  -", e)
        return 1
    print(f"OK: {len(qs)} questions valid; webapp bank in sync. "
          f"byDomain={meta.get('byDomain')} answerDist={meta.get('answerDistribution')}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
