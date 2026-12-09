"""Check a built CV for the things applicant tracking system (ATS) parsers and AI screeners commonly trip on.

Usage:
    python3 kit/scripts/check.py                         # base CV
    python3 kit/scripts/check.py jobs/cv/acme.json       # a variant (build it first with cv.py)
    python3 kit/scripts/check.py --base examples/maya/me/cv.json examples/maya/jobs/cv/tidewater.json

Extracts the PDF's text (pdftotext if installed, else pypdf) and reports:
  - page count, and a mostly empty last page
  - standard headings present, in order (in the CV's "lang", see cv.py)
  - characters the PDF font cannot show (they would print as empty boxes)
  - characters some parsers mangle (em/en dashes, curly quotes)
  - contact details present as text
  - the variant's "keywords" (the posting's must-have terms): present, and in the top third?
  - the variant's "criteria" (requirements as a screener would phrase them, each with
    CV phrases that evidence it): is there quotable evidence for each?
Exit code 0 = pass, 1 = fix the flagged items.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cv import (DEFAULT_BASE, DEFAULT_ORDER, console_safe, contact_lines, font_advice, headings_for,  # noqa: E402
                out_dir_for, output_stem, plain, require, resolve, unsupported_chars)

BAD_CHARS = {"—": "em dash", "–": "en dash", "“": "curly quote", "”": "curly quote",
             "‘": "curly apostrophe", "’": "curly apostrophe", "„": "low quote", "‚": "low quote"}


def fold(s):
    """Lower case without accents, so "Gestión" matches "gestion" (like facts.py does)."""
    s = unicodedata.normalize("NFKD", str(s).casefold())
    return "".join(c for c in s if not unicodedata.combining(c))


def pdf_text(path):
    if shutil.which("pdftotext"):
        try:
            return subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", path, "-"], capture_output=True,
                                  encoding="utf-8", errors="replace", check=True).stdout
        except (OSError, subprocess.CalledProcessError):
            pass
    reader = require("pypdf").PdfReader(path)
    return "\f".join(p.extract_text() or "" for p in reader.pages)


def main():
    console_safe()
    ap = argparse.ArgumentParser()
    ap.add_argument("variant", nargs="?")
    ap.add_argument("--base", default=DEFAULT_BASE)
    a = ap.parse_args()
    cv, variant = resolve(a.base, a.variant)
    pdf = os.path.join(out_dir_for(a.base), output_stem(cv) + ".pdf")
    if not os.path.exists(pdf):
        sys.exit(f"{pdf} not found: build it first with kit/scripts/cv.py")
    text = pdf_text(pdf)
    flat = fold(re.sub(r"\s+", " ", text))
    ok = True

    pages = len([p for p in text.split("\f") if p.strip()]) or 1
    print(f"File: {os.path.basename(pdf)}")
    print(f"Pages: {pages}" + ("  <-- over 2" if pages > 2 else ""))
    ok &= pages <= 2
    if pages > 1:
        last = [l for l in text.split("\f")[pages - 1].splitlines() if l.strip()]
        if len(last) < 20:
            print(f"  Last page has only {len(last)} lines: tighten to one page, or fill two")
            ok = False

    heads = headings_for(cv)
    expected = []
    for key in cv.get("section_order", DEFAULT_ORDER):
        if key in ("experience", "projects") and not (cv.get(key) or {}).get("order"):
            continue
        if key == "extra":
            expected += [ex["heading"].upper() for ex in cv.get("extra", [])]
        elif cv.get(key):
            expected.append(heads[key].upper())
    pos = {}
    for h in expected:
        mt = re.search(rf"^\s*{re.escape(h)}\s*$", text, re.M)
        if mt:
            pos[h] = mt.start()
    found = sorted(pos, key=pos.get)
    order_ok = found == expected
    print(f"Headings: {' > '.join(found)}" + ("" if order_ok else f"  <-- expected {' > '.join(expected)}"))
    ok &= order_ok

    for key in ("experience", "projects"):
        sec = cv.get(key) or {}
        if any(k in sec.get("order", []) for k in sec.get("compact", [])) and heads["compact"] not in text:
            print(f'  Label "{heads["compact"]}" for the short earlier roles is missing from the PDF')
            ok = False

    missing_glyphs = unsupported_chars(cv)
    print("Characters the font cannot show: " + ("none" if not missing_glyphs else "YES"))
    if missing_glyphs:
        print("  " + font_advice(missing_glyphs))
        ok = False

    bad = sorted({name for ch, name in BAD_CHARS.items() if ch in text})
    print("Risky characters: " + (", ".join(bad) if bad else "none"))
    ok &= not bad

    contacts = [fold(re.sub(r"^https?://(www\.)?", "", plain(x).strip()).rstrip("/")) for line in contact_lines(cv)
                for x in line if "@" in plain(x) or "." in plain(x)]
    missing_contact = [c for c in contacts if c not in flat]
    print("Contact in text: " + ("yes" if not missing_contact else "MISSING " + ", ".join(missing_contact)))
    ok &= not missing_contact

    keywords = variant.get("keywords", [])
    if keywords:
        top = flat[: len(flat) // 3]
        missing = [k for k in keywords if fold(k) not in flat]
        low = [k for k in keywords if fold(k) in flat and fold(k) not in top]
        print(f"Keywords: {len(keywords) - len(missing)}/{len(keywords)} present")
        if missing:
            print("  Missing (add only where true, or accept as a gap): " + ", ".join(missing))
        if low:
            print("  Present but not in the top third: " + ", ".join(low))
    elif a.variant:
        print('Keywords: none listed (add the posting\'s must-haves as "keywords")')

    criteria = variant.get("criteria", [])
    if criteria:
        print("Criteria (is there quotable evidence?):")
        for c in criteria:
            evidence = c.get("evidence", [])
            hits = [e for e in ([evidence] if isinstance(evidence, str) else evidence) if fold(e) in flat]
            print(f"  [{'meets' if hits else 'NO EVIDENCE'}] {c.get('criterion', '?')}" + (f'  <- "{hits[0]}"' if hits else ""))
            ok &= bool(hits)

    print("RESULT: " + ("pass" if ok else "fix the flagged items"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
