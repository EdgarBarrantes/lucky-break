"""Turn a plain text cover letter into a one-page PDF with the person's name and contact line on top.

Usage:
    python3 kit/scripts/letter.py jobs/postings/acme-letter.txt
    python3 kit/scripts/letter.py LETTER.txt [--base me/cv.json] [--out Name_Letter_Acme] [--force] [--open]

LETTER.txt is plain text: paragraphs separated by blank lines (single line breaks inside a paragraph are kept,
for an address or a sign-off). Put the date, greeting and closing in the text yourself. The name and contact line
come from the base CV (default me/cv.json), so the letter and the CV match.

Name: <Name>_<word for letter in the posting's language>_<Company> (words: kit/playbook/applying.md). An empty
name or one starting with "." is refused, and so is replacing a PDF whose name has no such word (use --force).
Output: jobs/cv/pdf/<name>.pdf next to the base file's me/ folder. The name is --out, else the letter file's name.
Keep the text file as the source, but not in the pdf folder (for example in jobs/postings/).
Fonts, page size (the base CV's "page") and the font fallback work as in cv.py. If the text does not fit one page
the script stops with a message and writes nothing. A "where:" line gives the folders to click through; with --open the last line is "opened: yes" or "opened: no".
Needs: pip install -r requirements.txt
"""
import argparse
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cv import (DEFAULT_BASE, console_safe, contact_item, contact_lines, font_advice, markup,  # noqa: E402
                out_dir_for, page_size, register_fonts, report_open, require, resolve, unsupported_chars, where_line)

LETTER_WORDS = ("letter", "carta", "lettre", "anschreiben", "lettera", "brief")
BAD = {"\u2014": "em dash", "\u2013": "en dash", "\u201c": "curly quote", "\u201d": "curly quote",
       "\u2018": "curly apostrophe", "\u2019": "curly apostrophe"}


def read_letter(path):
    try:
        with open(path, encoding="utf-8-sig") as f:
            text = f.read()
    except FileNotFoundError:
        sys.exit(f"File not found: {path}")
    except UnicodeDecodeError:
        sys.exit(f"{path} is not saved as UTF-8 text. Re-save it as UTF-8 and try again.")
    paragraphs = [p.strip("\n") for p in re.split(r"\n\s*\n", text.replace("\r\n", "\n")) if p.strip()]
    if not paragraphs:
        sys.exit(f"{path} is empty.")
    return paragraphs


def stem_of(name):
    name = os.path.basename(name)
    return name[:-4] if name.lower().endswith((".pdf", ".txt")) else name


def build_letter(cv, paragraphs):
    """Returns (pdf bytes, page count)."""
    require("reportlab")
    from reportlab.lib.colors import HexColor
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate, Spacer

    fonts = register_fonts(cv)
    accent_hex = cv.get("accent", "#0b6fa4")
    ink, muted = HexColor("#1a1a1a"), HexColor("#555555")
    size = 10.5
    name = ParagraphStyle("name", fontName=fonts["bold"], fontSize=17, leading=21, textColor=ink)
    contact = ParagraphStyle("contact", fontName=fonts["regular"], fontSize=8.8, leading=12, textColor=muted)
    body = ParagraphStyle("body", fontName=fonts["regular"], fontSize=size, leading=size * 1.45, textColor=ink,
                          spaceAfter=size * 0.8)
    s = [Paragraph(markup(cv["name"], accent_hex), name)]
    for line in contact_lines(cv):
        s.append(Paragraph(" &nbsp;|&nbsp; ".join(contact_item(x, accent_hex) for x in line), contact))
    s += [Spacer(1, 3), HRFlowable(width="100%", thickness=0.6, color=HexColor("#cccccc"), spaceAfter=12)]
    for p in paragraphs:
        s.append(Paragraph(markup(p, accent_hex).replace("\n", "<br/>"), body))
    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=page_size(cv), leftMargin=24 * mm, rightMargin=24 * mm, topMargin=18 * mm,
                            bottomMargin=18 * mm, title=f"{cv['name']} letter", author=cv["name"])
    doc.build(s)
    return buf.getvalue(), doc.page


def main():
    console_safe()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("letter", help="the letter as plain text")
    ap.add_argument("--base", default=DEFAULT_BASE, help="base CV JSON for the name and contact line (default: me/cv.json)")
    ap.add_argument("--out", help="name of the PDF without .pdf (default: the letter file's name)")
    ap.add_argument("--force", action="store_true", help="replace an existing PDF even if it does not look like a letter")
    ap.add_argument("--open", action="store_true", help="after building, open the PDF on screen (best effort)")
    a = ap.parse_args()
    cv, _ = resolve(a.base)
    paragraphs = read_letter(a.letter)
    found = sorted({BAD[c] for p in paragraphs for c in p if c in BAD})
    if found:
        print(f"Warning: the letter has {', '.join(found)}; some systems mangle them. Use plain characters.",
              file=sys.stderr)
    probe = dict(cv, summary="\n".join(paragraphs))  # so the font choice sees the letter's characters too
    bad = unsupported_chars(probe)
    if bad:
        print("Warning: " + font_advice(bad), file=sys.stderr)
    data, pages = build_letter(probe, paragraphs)
    if pages > 1:
        sys.exit(f"The letter does not fit on one page (it needs {pages}). Shorten it and run this again; "
                 "nothing was written.")
    out_dir = out_dir_for(a.base)
    os.makedirs(out_dir, exist_ok=True)
    stem = stem_of(a.out) if a.out is not None else stem_of(a.letter)
    if not stem or stem.startswith("."):
        sys.exit("--out needs a name that does not start with a dot, for example Maya_Ortiz_Letter_Acme.")
    pdf = os.path.join(out_dir, stem + ".pdf")
    if os.path.exists(pdf) and not a.force and not any(w in LETTER_WORDS for w in stem.lower().split("_")):
        sys.exit(f"{os.path.basename(pdf)} already exists and does not look like a letter (its name has no "
                 f"{'/'.join(LETTER_WORDS)}), so it was not replaced. Pick another --out name, or add --force.")
    with open(pdf, "wb") as f:
        f.write(data)
    print(pdf)
    print("pages: 1")
    print(where_line(pdf))
    if a.open:
        report_open(pdf)


if __name__ == "__main__":
    main()
