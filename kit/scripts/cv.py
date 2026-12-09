"""Build a one-column, ATS-friendly CV (PDF plus a plain-text copy) from JSON.

The base CV lives in me/cv.json. A variant JSON (one per application, in jobs/cv/)
overrides only what changes: headline, summary, bullets, order, skills. Dicts merge
key by key; lists are replaced whole.

Rule for variants: reorder, reword and choose emphasis freely, but never add a skill,
number or responsibility that isn't in me/facts.md.

Usage:
    python3 kit/scripts/cv.py                              # base CV
    python3 kit/scripts/cv.py jobs/cv/acme.json            # tailored CV
    python3 kit/scripts/cv.py --base examples/maya/me/cv.json examples/maya/jobs/cv/tidewater.json

Output goes to jobs/cv/pdf/ next to the base file's me/ folder: <output>.pdf and <output>.txt.
Needs: pip install -r requirements.txt

Language: "lang" in cv.json ("en", "es", "fr", "de") sets the default section headings.
"headings" overrides single ones. Fonts: Helvetica when every character fits it; otherwise
the bundled DejaVu Sans (kit/fonts/). "font" in cv.json names your own .ttf files for
scripts DejaVu lacks (Chinese, Japanese, Arabic, Hebrew...).
PDFs are built reproducibly (fixed internal date), so rebuilding unchanged input gives identical files.
"""
import argparse
import html
import importlib
import json
import os
import re
import sys
import unicodedata
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEFAULT_BASE = os.path.join(ROOT, "me", "cv.json")
FONT_DIR = os.path.join(ROOT, "kit", "fonts")

# To add a language, add one entry here (and nothing else): the five section headings plus
# "compact", the label above short earlier roles. check.py and the .txt copy read this table too.
LANGS = {
    "en": {"summary": "Summary", "experience": "Experience", "projects": "Projects",
           "skills": "Skills", "education": "Education", "compact": "Earlier roles"},
    "es": {"summary": "Perfil profesional", "experience": "Experiencia profesional", "projects": "Proyectos",
           "skills": "Competencias", "education": "Formación", "compact": "Experiencia anterior"},
    "fr": {"summary": "Profil", "experience": "Expériences professionnelles", "projects": "Projets",
           "skills": "Compétences", "education": "Formation", "compact": "Expériences antérieures"},
    "de": {"summary": "Profil", "experience": "Berufserfahrung", "projects": "Projekte",
           "skills": "Kenntnisse", "education": "Ausbildung", "compact": "Frühere Stationen"},
}
DEFAULT_HEADINGS = LANGS["en"]
DEFAULT_ORDER = ["summary", "experience", "projects", "skills", "education", "extra"]

BUNDLED_FONTS = {"regular": "DejaVuSans.ttf", "bold": "DejaVuSans-Bold.ttf", "italic": "DejaVuSans-Oblique.ttf"}
HELVETICA = {"regular": "Helvetica", "bold": "Helvetica-Bold", "italic": "Helvetica-Oblique"}
# Keys that hold settings, not text that ends up on the page.
NOT_TEXT = {"font", "font_size", "accent", "page", "output", "lang", "section_order", "keywords", "criteria"}


def console_safe():
    """Printing accents or other scripts must not crash a Windows console."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")


def require(module):
    """Import a dependency, or stop with a one-line message instead of a traceback."""
    try:
        return importlib.import_module(module)
    except ImportError:
        sys.exit(f"The Python package {module.split('.')[0]} is not installed. Run: pip install -r requirements.txt")


def load(path):
    try:
        with open(path, encoding="utf-8-sig") as f:  # utf-8-sig also accepts a Windows Notepad BOM
            text = f.read()
    except FileNotFoundError:
        sys.exit(f"File not found: {path}")
    except UnicodeDecodeError:
        sys.exit(f"{path} is not saved as UTF-8 text. Re-save it as UTF-8 and try again.")
    if not text.strip():
        sys.exit(f"{path} is empty.")
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        sys.exit(f"{path} is not valid JSON: {e.msg} at line {e.lineno}, column {e.colno}. "
                 "Look for a missing comma, quote or bracket near there.")
    if not isinstance(data, dict):
        sys.exit(f"{path} must contain a JSON object ({{ ... }}).")
    return data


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
    cv = merge(cv, variant)
    validate(cv)
    return cv, variant


def validate(cv):
    """Stop with a plain message for the mistakes people make when editing the JSON by hand."""
    if not cv.get("name") or str(cv["name"]).startswith("TODO"):
        sys.exit("me/cv.json has no name yet. Run the setup interview first (ask Claude: 'set me up').")
    if cv.get("lang", "en") not in LANGS:
        print(f'Warning: unknown "lang" {cv["lang"]!r}; using English headings. '
              f'Known: {", ".join(LANGS)}. Set "headings" by hand for other languages.', file=sys.stderr)
    for key in ("experience", "projects"):
        sec = cv.get(key) or {}
        for k in sec.get("order", []) + sec.get("compact", []):
            if k not in sec.get("items", {}):
                sys.exit(f'"{key}" lists "{k}" but there is no such entry under "{key}" > "items". '
                         f'Known entries: {", ".join(sec.get("items", {})) or "none"}.')
        for k, item in sec.get("items", {}).items():
            if not item.get("title"):
                sys.exit(f'"{key}" > "{k}" has no "title".')
            for u in item.get("use", []) if item.get("library") else []:
                if u not in item["library"]:
                    sys.exit(f'"{key}" > "{k}" uses "{u}", which is not in its "library". '
                             f'Library entries: {", ".join(item["library"])}.')
            if not isinstance(item.get("bullets", []), list):
                sys.exit(f'"{key}" > "{k}" > "bullets" must be a list of strings.')
    for sk in cv.get("skills") or []:
        if not (isinstance(sk, list) and len(sk) == 2):
            sys.exit('Each "skills" entry must be a pair: ["Label", "text"].')
    for e in cv.get("education") or []:
        if isinstance(e, dict) and not e.get("title"):
            sys.exit('An "education" entry given as an object needs a "title".')
    for ex in cv.get("extra") or []:
        if not ex.get("heading"):
            sys.exit('Each "extra" section needs a "heading".')
    fonts = cv.get("font") or {}
    bad = [k for k in fonts if k not in BUNDLED_FONTS]
    if bad:
        sys.exit(f'"font" has unknown keys: {", ".join(bad)}. Use "regular", "bold" and "italic".')


def headings_for(cv):
    return {**LANGS.get(cv.get("lang", "en"), LANGS["en"]), **cv.get("headings", {})}


def output_stem(cv):
    name = os.path.basename(str(cv.get("output") or ""))
    if name.lower().endswith((".pdf", ".txt")):
        name = name[:-4]
    return name or re.sub(r"\W+", "_", cv["name"]).strip("_") + "_CV"


def out_dir_for(base_path):
    me_dir = os.path.dirname(os.path.abspath(base_path))
    return os.path.join(os.path.dirname(me_dir), "jobs", "cv", "pdf")


# ---------- fonts ----------

def cv_strings(cv):
    """Every piece of text that ends up on the page."""
    out = [cv["name"], cv.get("headline", ""), cv.get("summary", "")] + list(headings_for(cv).values())
    out += [x for line in contact_lines(cv) for x in line]
    for key in ("experience", "projects"):
        sec = cv.get(key) or {}
        for k in sec.get("order", []):
            it = sec["items"][k]
            out += [it["title"], it.get("when", ""), it.get("years", ""), it.get("summary", "")] + bullets_of(it)
    out += [t for sk in cv.get("skills") or [] for t in sk]
    for e in cv.get("education") or []:
        out += [e] if isinstance(e, str) else [e["title"], e.get("when", "")] + bullets_of(e)
    for ex in cv.get("extra") or []:
        out += [ex["heading"]] + list(ex.get("lines", []))
    return [str(t) for t in out if t]


def fits_helvetica(texts):
    """Helvetica in a PDF is WinAnsi, which is Windows-1252 (covers French, German, Spanish...)."""
    for t in texts:
        try:
            (t + t.upper()).encode("cp1252")
        except UnicodeEncodeError:
            return False
    return True


def font_paths(cv):
    """None for Helvetica, else {"regular": path, "bold": path, "italic": path}."""
    own = cv.get("font")
    if own:
        paths = {k: (p if os.path.isabs(p) else os.path.join(ROOT, p)) for k, p in own.items()}
        if "regular" not in paths:
            sys.exit('"font" needs at least a "regular" entry, for example {"regular": "C:/Windows/Fonts/arial.ttf"}.')
        paths.setdefault("bold", paths["regular"])
        paths.setdefault("italic", paths["regular"])
    elif fits_helvetica(cv_strings(cv)):
        return None
    else:
        paths = {k: os.path.join(FONT_DIR, f) for k, f in BUNDLED_FONTS.items()}
    for p in paths.values():
        if not os.path.exists(p):
            sys.exit(f'Font file not found: {p}. Check the "font" setting in cv.json.')
    return paths


_FACES = {}


def glyphs_of(path):
    if path not in _FACES:
        ttfonts = require("reportlab.pdfbase.ttfonts")
        _FACES[path] = set(ttfonts.TTFont("probe", path).face.charToGlyph)
    return _FACES[path]


def unsupported_chars(cv):
    """Characters in the CV that the chosen font cannot draw (they would show as empty boxes)."""
    paths = font_paths(cv)
    chars = {c for t in cv_strings(cv) for c in t + t.upper()
             if not c.isspace() and not unicodedata.category(c).startswith("C")}
    if paths is None:
        return []
    have = [glyphs_of(p) for p in set(paths.values())]
    return sorted(c for c in chars if any(ord(c) not in g for g in have))


def font_advice(chars):
    shown = " ".join(chars[:12]) + (f" (and {len(chars) - 12} more)" if len(chars) > 12 else "")
    return (f"These characters cannot be shown by the CV font: {shown}. They would appear as empty boxes. "
            'Set "font" in me/cv.json to a .ttf font that has them, for example '
            '{"regular": "C:/Windows/Fonts/arial.ttf"} (add "bold" and "italic" files if you have them).')


def register_fonts(cv):
    paths = font_paths(cv)
    if paths is None:
        return dict(HELVETICA)
    pdfmetrics = require("reportlab.pdfbase.pdfmetrics")
    ttfonts = require("reportlab.pdfbase.ttfonts")
    names = {}
    for key, path in paths.items():
        names[key] = f"CV-{key}-{zlib.crc32(path.encode('utf-8')):08x}"
        pdfmetrics.registerFont(ttfonts.TTFont(names[key], path))
    # Lets <b> and <i> inside a paragraph pick the bold and italic files.
    pdfmetrics.registerFontFamily(names["regular"], normal=names["regular"], bold=names["bold"],
                                  italic=names["italic"], boldItalic=names["italic"])
    return names


# ---------- text helpers ----------

LINK_MD = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
BOLD_MD = re.compile(r"\*\*(.+?)\*\*")
URLISH = re.compile(r"^(https?://)?[\w-]+(\.[\w-]+)+(/\S*)?$")


def plain(s):
    """Markdown links and **bold** -> plain text for the .txt copy."""
    return BOLD_MD.sub(r"\1", LINK_MD.sub(lambda m: m.group(1), str(s)))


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
    s = str(s)
    parts, last = [], 0
    for m in LINK_MD.finditer(s):
        parts.append(html.escape(s[last:m.start()], quote=False))
        url = m.group(2) if m.group(2).startswith("http") else "https://" + m.group(2)
        parts.append(f'<link href="{html.escape(url)}" color="{accent}">{html.escape(m.group(1), quote=False)}</link>')
        last = m.end()
    parts.append(html.escape(s[last:], quote=False))
    return BOLD_MD.sub(r"<b>\1</b>", "".join(parts))


def bullets_of(item):
    if item.get("library") and item.get("use"):
        return [item["library"][k] for k in item["use"]]
    return item.get("bullets", [])


def contact_lines(cv):
    c = cv.get("contact", [])
    if c and all(isinstance(x, str) for x in c):
        return [c]
    return c


def compact_parts(r):
    """(title, when, text) of an earlier role; when and text may be empty."""
    text = r.get("summary") or (bullets_of(r) or [""])[0]
    return r["title"], r.get("years") or r.get("when") or "", text


# ---------- PDF ----------

def build_pdf(cv, out):
    require("reportlab")
    from reportlab.lib.colors import HexColor
    from reportlab.lib.pagesizes import A4, LETTER
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import HRFlowable, KeepTogether, Paragraph, SimpleDocTemplate, Spacer

    fonts = register_fonts(cv)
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
    heads = headings_for(cv)
    m = lambda s: markup(s, accent_hex)  # noqa: E731

    def section(title):
        return [Paragraph(m(title.upper()), st["h"]),
                HRFlowable(width="100%", thickness=0.6, color=HexColor("#cccccc"), spaceAfter=3)]

    def block_parts(item):
        parts = [Paragraph(m(item["title"]), st["role"])]
        if item.get("when"):
            parts.append(Paragraph(m(item["when"]), st["meta"]))
        return parts + [Paragraph(m(b), st["bul"], bulletText="\u2022") for b in bullets_of(item)]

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
            s += [KeepTogether(block_parts(items[k])) for k in order if k not in compact]
            rest = [items[k] for k in order if k in compact]
            if rest:
                s.append(Paragraph(m(heads["compact"]), st["role"]))
                for r in rest:
                    title, when, text = compact_parts(r)
                    line = f"<b>{m(title)}</b>" + (f", {m(when)}" if when else "") + (f": {m(text)}" if text else "")
                    s.append(Paragraph(line, st["bul"], bulletText="\u2022"))
        elif key == "skills" and cv.get("skills"):
            s += section(heads["skills"])
            s += [Paragraph(f"<b>{m(label)}:</b> {m(text)}", st["body"]) for label, text in cv["skills"]]
        elif key == "education" and cv.get("education"):
            parts = section(heads["education"])
            for e in cv["education"]:
                parts += block_parts(e) if isinstance(e, dict) else [Paragraph(m(e), st["body"])]
            s.append(KeepTogether(parts))
        elif key == "extra":
            for ex in cv.get("extra", []):
                parts = section(ex["heading"])
                parts += [Paragraph(m(x), st["bul"], bulletText="\u2022") for x in ex.get("lines", [])]
                s.append(KeepTogether(parts))

    page = LETTER if str(cv.get("page", "A4")).lower() == "letter" else A4
    doc = SimpleDocTemplate(out, pagesize=page, leftMargin=17 * mm, rightMargin=17 * mm, topMargin=13 * mm,
                            bottomMargin=11 * mm, title=f"{cv['name']} CV", author=cv["name"], invariant=1)
    doc.build(s)
    return doc.page


# ---------- plain text (for pasting into forms) ----------

def build_txt(cv):
    heads = headings_for(cv)
    L = [plain(cv["name"])]
    if cv.get("headline"):
        L.append(plain(cv["headline"]))
    L += [" | ".join(plain(x) for x in line) for line in contact_lines(cv)]
    for key in cv.get("section_order", DEFAULT_ORDER):
        if key == "summary" and cv.get("summary"):
            L += ["", heads["summary"].upper(), plain(cv["summary"])]
        elif key in ("experience", "projects"):
            sec = cv.get(key) or {}
            if not sec.get("order"):
                continue
            L += ["", heads[key].upper()]
            compact = sec.get("compact", [])
            for k in [k for k in sec["order"] if k not in compact]:
                it = sec["items"][k]
                when = it.get("when") or it.get("years")
                L += ["", plain(it["title"]) + (f" ({plain(when)})" if when else "")]
                L += [f"- {plain(b)}" for b in (bullets_of(it) or ([it["summary"]] if it.get("summary") else []))]
            rest = [sec["items"][k] for k in sec["order"] if k in compact]
            if rest:
                L += ["", heads["compact"]]
                for r in rest:
                    title, when, text = compact_parts(r)
                    L.append("- " + plain(title) + (f", {plain(when)}" if when else "") + (f": {plain(text)}" if text else ""))
        elif key == "skills" and cv.get("skills"):
            L += ["", heads["skills"].upper()] + [f"{plain(a)}: {plain(b)}" for a, b in cv["skills"]]
        elif key == "education" and cv.get("education"):
            L += ["", heads["education"].upper()]
            for e in cv["education"]:
                L.append(plain(e) if isinstance(e, str) else plain(e["title"]) + (f" ({plain(e['when'])})" if e.get("when") else ""))
        elif key == "extra":
            for ex in cv.get("extra", []):
                L += ["", ex["heading"].upper()] + [f"- {plain(x)}" for x in ex.get("lines", [])]
    return "\n".join(L).replace("&nbsp;", " ") + "\n"


def main():
    console_safe()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("variant", nargs="?", help="variant JSON with overrides for one application")
    ap.add_argument("--base", default=DEFAULT_BASE, help="base CV JSON (default: me/cv.json)")
    a = ap.parse_args()
    cv, _ = resolve(a.base, a.variant)
    out_dir = out_dir_for(a.base)
    os.makedirs(out_dir, exist_ok=True)
    stem = output_stem(cv)
    pdf = os.path.join(out_dir, stem + ".pdf")
    bad = unsupported_chars(cv)
    if bad:
        print("Warning: " + font_advice(bad), file=sys.stderr)
    pages = build_pdf(cv, pdf)
    with open(os.path.join(out_dir, stem + ".txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(build_txt(cv))
    print(pdf)
    print(f"pages: {pages}" + ("  (aim for one full page, two at most)" if pages > 1 else ""))


if __name__ == "__main__":
    main()
