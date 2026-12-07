"""Build a one-column, ATS-friendly CV (PDF plus a plain-text copy) from JSON.

The base CV lives in me/cv.json. A variant JSON (one per application, in jobs/cv/)
overrides only what changes: headline, summary, bullets, order, skills. Dicts merge
key by key; lists are replaced whole.

Rule for variants: reorder, reword and choose emphasis freely, but never add a skill,
number or responsibility that isn't in me/facts.md.

Usage:
    python3 kit/scripts/cv.py                              # base CV
    python3 kit/scripts/cv.py jobs/cv/acme.json            # tailored CV
    python3 kit/scripts/cv.py --base examples/maya/me/cv.json examples/maya/jobs/cv/northwind.json

Output goes to jobs/cv/pdf/ next to the base file's me/ folder: <output>.pdf and <output>.txt.
Needs: pip install reportlab
"""
import argparse
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEFAULT_BASE = os.path.join(ROOT, "me", "cv.json")

DEFAULT_HEADINGS = {
    "summary": "Summary", "experience": "Experience", "projects": "Projects",
    "skills": "Skills", "education": "Education", "compact": "Earlier roles",
}
DEFAULT_ORDER = ["summary", "experience", "projects", "skills", "education", "extra"]


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def merge(base, over):
    """Recursive merge: dicts merge, everything else is replaced."""
    out = json.loads(json.dumps(base))
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = merge(out[k], v)
        else:
            out[k] = v
    return out


def resolve(base_path, variant_path=None):
    cv = load(base_path)
    variant = load(variant_path) if variant_path else {}
    return merge(cv, variant), variant


def out_dir_for(base_path):
    me_dir = os.path.dirname(os.path.abspath(base_path))
    return os.path.join(os.path.dirname(me_dir), "jobs", "cv", "pdf")


# ---------- text helpers ----------

LINK_MD = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
URLISH = re.compile(r"^(https?://)?[\w-]+(\.[\w-]+)+(/\S*)?$")


def plain(s):
    """Markdown links -> 'text (url)'-free plain text for the .txt copy."""
    return LINK_MD.sub(lambda m: m.group(1), s)


def contact_item(s, accent):
    s = s.strip()
    if "@" in s and " " not in s and "/" not in s:
        return f'<link href="mailto:{html.escape(s)}" color="{accent}">{html.escape(s)}</link>'
    if URLISH.match(s):
        url = s if s.startswith("http") else "https://" + s
        text = re.sub(r"^https?://(www\.)?", "", s).rstrip("/")
        return f'<link href="{html.escape(url)}" color="{accent}">{html.escape(text)}</link>'
    return markup(s, accent)


def markup(s, accent="#0b6fa4"):
    """Escape user text for reportlab, keeping [text](url) links and **bold**."""
    parts, last = [], 0
    for m in LINK_MD.finditer(s):
        parts.append(html.escape(s[last:m.start()], quote=False))
        url = m.group(2) if m.group(2).startswith("http") else "https://" + m.group(2)
        parts.append(f'<link href="{html.escape(url)}" color="{accent}">{html.escape(m.group(1), quote=False)}</link>')
        last = m.end()
    parts.append(html.escape(s[last:], quote=False))
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", "".join(parts))


def bullets_of(item):
    if item.get("library") and item.get("use"):
        return [item["library"][k] for k in item["use"]]
    return item.get("bullets", [])


def contact_lines(cv):
    c = cv.get("contact", [])
    if c and all(isinstance(x, str) for x in c):
        return [c]
    return c


# ---------- PDF ----------

def build_pdf(cv, out):
    from reportlab.lib.colors import HexColor
    from reportlab.lib.pagesizes import A4, LETTER
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import HRFlowable, KeepTogether, Paragraph, SimpleDocTemplate, Spacer

    fonts = {"regular": "Helvetica", "bold": "Helvetica-Bold", "italic": "Helvetica-Oblique"}
    if cv.get("font"):  # {"regular": "path.ttf", "bold": "...", "italic": "..."} for non-Latin scripts
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        for key, path in cv["font"].items():
            name = f"CV-{key}"
            pdfmetrics.registerFont(TTFont(name, os.path.join(ROOT, path) if not os.path.isabs(path) else path))
            fonts[key] = name

    accent_hex = cv.get("accent", "#0b6fa4")
    ink, muted, accent = HexColor("#1a1a1a"), HexColor("#555555"), HexColor(accent_hex)
    size = cv.get("font_size", 9.2)
    st = {
        "name": ParagraphStyle("name", fontName=fonts["bold"], fontSize=20, leading=24, textColor=ink),
        "tag": ParagraphStyle("tag", fontName=fonts["regular"], fontSize=10.5, leading=14, textColor=accent),
        "contact": ParagraphStyle("contact", fontName=fonts["regular"], fontSize=8.8, leading=12, textColor=muted),
        "h": ParagraphStyle("h", fontName=fonts["bold"], fontSize=10, leading=13, textColor=accent, spaceBefore=7, spaceAfter=2),
        "body": ParagraphStyle("body", fontName=fonts["regular"], fontSize=size, leading=size * 1.35, textColor=ink),
        "role": ParagraphStyle("role", fontName=fonts["bold"], fontSize=size + 0.4, leading=12.5, textColor=ink, spaceBefore=4),
        "meta": ParagraphStyle("meta", fontName=fonts["italic"], fontSize=8.6, leading=11, textColor=muted),
    }
    st["bul"] = ParagraphStyle("bul", parent=st["body"], leftIndent=10, bulletIndent=0, spaceBefore=1)
    heads = {**DEFAULT_HEADINGS, **cv.get("headings", {})}
    m = lambda s: markup(s, accent_hex)  # noqa: E731

    def section(title):
        return [Paragraph(m(title.upper()), st["h"]),
                HRFlowable(width="100%", thickness=0.6, color=HexColor("#cccccc"), spaceAfter=3)]

    def block(item):
        parts = [Paragraph(m(item["title"]), st["role"])]
        if item.get("when"):
            parts.append(Paragraph(m(item["when"]), st["meta"]))
        parts += [Paragraph(m(b), st["bul"], bulletText="•") for b in bullets_of(item)]
        return KeepTogether(parts)

    s = [Paragraph(m(cv["name"]), st["name"])]
    if cv.get("headline"):
        s.append(Paragraph(m(cv["headline"]), st["tag"]))
    s.append(Spacer(1, 2))
    for line in contact_lines(cv):
        s.append(Paragraph(" &nbsp;|&nbsp; ".join(contact_item(x, accent_hex) for x in line), st["contact"]))

    for key in cv.get("section_order", DEFAULT_ORDER):
        if key == "summary" and cv.get("summary"):
            s += section(heads["summary"]) + [Paragraph(m(cv["summary"]), st["body"])]
        elif key in ("experience", "projects"):
            sec = cv.get(key) or {}
            items, order = sec.get("items", {}), sec.get("order", [])
            compact = sec.get("compact", [])
            if not order:
                continue
            s += section(heads[key])
            s += [block(items[k]) for k in order if k not in compact]
            rest = [items[k] for k in order if k in compact]
            if rest:
                s.append(Paragraph(m(heads["compact"]), st["role"]))
                for r in rest:
                    text = r.get("summary") or (bullets_of(r) or [""])[0]
                    s.append(Paragraph(f"<b>{m(r['title'])}</b>, {m(r.get('years', r.get('when', '')))}: {m(text)}",
                                       st["bul"], bulletText="•"))
        elif key == "skills" and cv.get("skills"):
            s += section(heads["skills"])
            s += [Paragraph(f"<b>{m(label)}:</b> {m(text)}", st["body"]) for label, text in cv["skills"]]
        elif key == "education" and cv.get("education"):
            parts = section(heads["education"])
            for e in cv["education"]:
                parts.append(block(e) if isinstance(e, dict) else Paragraph(m(e), st["body"]))
            s.append(KeepTogether(parts))
        elif key == "extra":
            for ex in cv.get("extra", []):
                parts = section(ex["heading"])
                parts += [Paragraph(m(x), st["bul"], bulletText="•") for x in ex.get("lines", [])]
                s.append(KeepTogether(parts))

    page = LETTER if cv.get("page", "A4").lower() == "letter" else A4
    doc = SimpleDocTemplate(out, pagesize=page, leftMargin=17 * mm, rightMargin=17 * mm, topMargin=13 * mm,
                            bottomMargin=11 * mm, title=f"{cv['name']} CV", author=cv["name"])
    doc.build(s)
    return doc.page


# ---------- plain text (for pasting into forms) ----------

def build_txt(cv):
    heads = {**DEFAULT_HEADINGS, **cv.get("headings", {})}
    L = [cv["name"]]
    if cv.get("headline"):
        L.append(cv["headline"])
    L += [" | ".join(line) for line in contact_lines(cv)]
    for key in cv.get("section_order", DEFAULT_ORDER):
        if key == "summary" and cv.get("summary"):
            L += ["", heads["summary"].upper(), plain(cv["summary"])]
        elif key in ("experience", "projects"):
            sec = cv.get(key) or {}
            if not sec.get("order"):
                continue
            L += ["", heads[key].upper()]
            for k in sec["order"]:
                it = sec["items"][k]
                when = it.get("when") or it.get("years")
                L += ["", plain(it["title"]) + (f" ({plain(when)})" if when else "")]
                L += [f"- {plain(b)}" for b in (bullets_of(it) or ([it["summary"]] if it.get("summary") else []))]
        elif key == "skills" and cv.get("skills"):
            L += ["", heads["skills"].upper()] + [f"{a}: {plain(b)}" for a, b in cv["skills"]]
        elif key == "education" and cv.get("education"):
            L += ["", heads["education"].upper()]
            for e in cv["education"]:
                L.append(plain(e) if isinstance(e, str) else plain(e["title"]) + (f" ({e['when']})" if e.get("when") else ""))
        elif key == "extra":
            for ex in cv.get("extra", []):
                L += ["", ex["heading"].upper()] + [f"- {plain(x)}" for x in ex.get("lines", [])]
    return "\n".join(L).replace("&nbsp;", " ") + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("variant", nargs="?", help="variant JSON with overrides for one application")
    ap.add_argument("--base", default=DEFAULT_BASE, help="base CV JSON (default: me/cv.json)")
    a = ap.parse_args()
    cv, _ = resolve(a.base, a.variant)
    if not cv.get("name") or cv["name"].startswith("TODO"):
        sys.exit("me/cv.json has no name yet. Run the setup interview first (ask Claude: 'set me up').")
    out_dir = out_dir_for(a.base)
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.splitext(cv.get("output") or re.sub(r"\W+", "_", cv["name"]) + "_CV")[0]
    pdf = os.path.join(out_dir, stem + ".pdf")
    pages = build_pdf(cv, pdf)
    with open(os.path.join(out_dir, stem + ".txt"), "w", encoding="utf-8") as f:
        f.write(build_txt(cv))
    print(pdf)
    print(f"pages: {pages}" + ("  (aim for one full page, two at most)" if pages > 1 else ""))


if __name__ == "__main__":
    main()
