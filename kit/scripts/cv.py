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
    python3 kit/scripts/cv.py --open                       # also show the PDF on screen (best effort)

Output goes next to the base file's me/ folder: jobs/cv/pdf/<output>.pdf and jobs/cv/text/<output>.txt.
A "where:" line gives the folders to click through to the file. With --open the last line printed is
"opened: yes" or "opened: no": say "I have opened" only on yes.
Needs: pip install -r requirements.txt

Language: "lang" in cv.json ("en", "es", "fr", "de", "it", "pt", "nl") sets the default section headings.
"headings" overrides single ones. Fonts: Helvetica when every character fits it; otherwise
the bundled DejaVu Sans (kit/fonts/). "font" in cv.json names your own .ttf files for
scripts DejaVu lacks (Chinese, Japanese, Arabic, Hebrew...).
The PDF carries the date it was built. To make a build reproducible (the examples and the tests do this),
set the environment variable SOURCE_DATE_EPOCH to a fixed number of seconds, for example 1767268800.
"""
import argparse
import html
import importlib
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEFAULT_BASE = os.path.join(ROOT, "me", "cv.json")
FONT_DIR = os.path.join(ROOT, "kit", "fonts")

# To add a language, add one entry here (and nothing else): the five section headings plus
# "compact" (the label above short earlier roles) and "colon" (what follows a label such as "Skills";
# French puts a space before it). check.py and the .txt copy read this table too.
LANGS = {
    "en": {"summary": "Summary", "experience": "Experience", "projects": "Projects",
           "skills": "Skills", "education": "Education", "compact": "Earlier roles", "colon": ":"},
    "es": {"summary": "Perfil profesional", "experience": "Experiencia profesional", "projects": "Proyectos",
           "skills": "Competencias", "education": "Formación", "compact": "Experiencia anterior", "colon": ":"},
    "fr": {"summary": "Profil", "experience": "Expérience professionnelle", "projects": "Projets",
           "skills": "Compétences", "education": "Formation", "compact": "Expériences antérieures", "colon": " :"},
    "de": {"summary": "Profil", "experience": "Berufserfahrung", "projects": "Projekte",
           "skills": "Kenntnisse", "education": "Ausbildung", "compact": "Frühere Stationen", "colon": ":"},
    "it": {"summary": "Profilo", "experience": "Esperienza professionale", "projects": "Progetti",
           "skills": "Competenze", "education": "Istruzione e formazione", "compact": "Esperienze precedenti", "colon": ":"},
    "pt": {"summary": "Perfil", "experience": "Experiência profissional", "projects": "Projetos",
           "skills": "Competências", "education": "Formação", "compact": "Experiências anteriores", "colon": ":"},
    "nl": {"summary": "Profiel", "experience": "Werkervaring", "projects": "Projecten",
           "skills": "Vaardigheden", "education": "Opleiding", "compact": "Eerdere functies", "colon": ":"},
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
    pkg = module.split(".")[0]
    try:
        return importlib.import_module(module)
    except ModuleNotFoundError as e:
        if e.name is None or e.name.split(".")[0] == pkg:
            sys.exit(f"The Python package {pkg} is not installed. Run: pip install -r requirements.txt")
        sys.exit(f"{pkg} is installed but does not work with this Python: {e}")
    except ImportError as e:
        sys.exit(f"{pkg} is installed but does not work with this Python: {e}")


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
        sys.exit("me/cv.json has no name yet. Run the setup interview first (ask Claude: 'help me find a job').")
    if cv.get("lang", "en") not in LANGS:
        print(f'Warning: unknown "lang" {cv["lang"]!r}; using English headings. '
              f'Known: {", ".join(LANGS)}. Set "headings" by hand for other languages.', file=sys.stderr)
    contact = cv.get("contact", [])
    if not (isinstance(contact, str) or (isinstance(contact, list) and (
            all(isinstance(x, str) for x in contact)
            or all(isinstance(x, list) and all(isinstance(y, str) for y in x) for x in contact)))):
        sys.exit('"contact" must be a list of text items, or a list of such lists (one per line): '
                 '["City", "me@example.com"] or [["City", "me@example.com"], ["linkedin.com/in/me"]].')
    order = cv.get("section_order", DEFAULT_ORDER)
    unknown = [k for k in order if k not in DEFAULT_ORDER] if isinstance(order, list) else ["?"]
    if unknown:
        sys.exit(f'"section_order" has unknown entries: {", ".join(map(str, unknown))}. '
                 f'Valid ones: {", ".join(DEFAULT_ORDER)}.')
    size = cv.get("font_size", 9.2)
    if isinstance(size, bool) or not isinstance(size, (int, float)) or not 5 <= size <= 20:
        sys.exit('"font_size" must be a number between 5 and 20, for example 9.2.')
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", str(cv.get("accent", "#0b6fa4"))):
        sys.exit('"accent" must be a colour written as #rrggbb, for example "#0b6fa4".')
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
        if not isinstance(ex, dict) or not ex.get("heading"):
            sys.exit('Each "extra" section must be an object with a "heading" and a list of "lines", for example '
                     '{"heading": "Languages", "lines": ["Spanish (native)"]}.')
        if not isinstance(ex.get("lines", []), list):
            sys.exit(f'"extra" > "{ex["heading"]}" > "lines" must be a list of strings.')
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


def text_dir_for(base_path):
    """The plain-text copies live apart from the PDFs, so the person sees only PDFs in the pdf folder."""
    return os.path.join(os.path.dirname(out_dir_for(base_path)), "text")


def page_size(cv):
    pagesizes = require("reportlab.lib.pagesizes")
    return pagesizes.LETTER if str(cv.get("page", "A4")).lower() == "letter" else pagesizes.A4


# ---------- fonts ----------

def cv_strings(cv):
    """Every piece of text that ends up on the page."""
    heads = {k: v for k, v in headings_for(cv).items() if k != "colon"}
    out = [cv["name"], cv.get("headline", ""), cv.get("summary", "")] + list(heads.values())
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
    scripts = []
    for c in chars:
        try:
            name = unicodedata.name(c).split()[0].title()
        except ValueError:
            continue
        if name not in scripts:
            scripts.append(name)
    covers = f" that covers {', '.join(scripts[:3])}" if scripts else ""
    return (f"These characters cannot be shown by the CV font: {shown}. They would appear as empty boxes. "
            f'Set "font" in me/cv.json to a .ttf font{covers} (for Chinese, Japanese, Korean, Arabic or Hebrew, '
            'a Noto font for that script), for example {"regular": "C:/path/to/font.ttf"} '
            '(add "bold" and "italic" files if you have them).')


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
    if isinstance(c, str):
        return [[c]]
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
    colon = heads["colon"]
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
                    line = f"<b>{m(title)}</b>" + (f", {m(when)}" if when else "") + (f"{colon} {m(text)}" if text else "")
                    s.append(Paragraph(line, st["bul"], bulletText="\u2022"))
        elif key == "skills" and cv.get("skills"):
            s += section(heads["skills"])
            s += [Paragraph(f"<b>{m(label)}{colon}</b> {m(text)}", st["body"]) for label, text in cv["skills"]]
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

    doc = SimpleDocTemplate(out, pagesize=page_size(cv), leftMargin=17 * mm, rightMargin=17 * mm, topMargin=13 * mm,
                            bottomMargin=11 * mm, title=f"{cv['name']} CV", author=cv["name"])
    doc.build(s)
    return doc.page


# ---------- plain text (for pasting into forms) ----------

def build_txt(cv):
    heads = headings_for(cv)
    colon = heads["colon"]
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
                    L.append("- " + plain(title) + (f", {plain(when)}" if when else "") + (f"{colon} {plain(text)}" if text else ""))
        elif key == "skills" and cv.get("skills"):
            L += ["", heads["skills"].upper()] + [f"{plain(a)}{colon} {plain(b)}" for a, b in cv["skills"]]
        elif key == "education" and cv.get("education"):
            L += ["", heads["education"].upper()]
            for e in cv["education"]:
                L.append(plain(e) if isinstance(e, str) else plain(e["title"]) + (f" ({plain(e['when'])})" if e.get("when") else ""))
        elif key == "extra":
            for ex in cv.get("extra", []):
                L += ["", ex["heading"].upper()] + [f"- {plain(x)}" for x in ex.get("lines", [])]
    return "\n".join(L).replace("&nbsp;", " ") + "\n"


def open_file(path):
    """Show a file in the system viewer. True only if an opener ran and reported success.

    Never an error. False when LUCKY_BREAK_NO_OPEN is set, with no screen, or when no viewer is available.
    """
    if os.environ.get("LUCKY_BREAK_NO_OPEN"):
        return False
    try:
        if os.name == "nt":
            os.startfile(path)  # noqa: S606
            return True
        if sys.platform == "darwin":
            cmd = ["open", path]
        elif shutil.which("xdg-open") and (os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")):
            cmd = ["xdg-open", path]
        else:
            return False
        proc = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            return proc.wait(timeout=8) == 0
        except subprocess.TimeoutExpired:
            return True  # still running: the viewer is up
    except Exception:  # noqa: BLE001
        return False


def where_line(path):
    """Folders to click through, from the folder the person opened (the parent when the work is in job-search)."""
    here = os.getcwd()
    path = os.path.abspath(path)
    # the folder that holds jobs/, even when run from me/ or kit/ inside it
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(path))))
    if os.path.isdir(os.path.join(root, "jobs")):
        try:
            inside = os.path.relpath(here, root)
            if not inside.startswith(".."):
                here = root
        except ValueError:
            pass
    if os.path.basename(here) == "job-search":
        here = os.path.dirname(here)
    try:
        rel = os.path.relpath(path, here)
    except ValueError:  # another drive on Windows
        rel = ".."
    if rel.startswith(".."):
        rel = os.path.relpath(path, os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(path)))))
    return "where: " + " > ".join(rel.replace("\\", "/").split("/"))


def report_open(path):
    print("opened: " + ("yes" if open_file(path) else "no"))


CORE_LINES = ("Name on CV", "Location for CV", "Spoken languages", "Allowed to work in", "Target roles", "Pay floor")


def profile_note(base_path):
    """Reminders for Claude about the notes next to the base CV (never an error).

    Only for a person's folder (a jobs/ folder with the tracker next to me/), not the examples.
    """
    me = os.path.dirname(os.path.abspath(base_path))
    jobs = os.path.join(os.path.dirname(me), "jobs")
    notes = []
    try:
        with open(os.path.join(me, "profile.md"), encoding="utf-8") as f:
            lines = [line.strip() for line in f]
    except OSError:
        return None
    setup = next((x.lower() for x in lines if x.lower().startswith("setup:")), "")
    empty = [x[2:-1].strip() for x in lines if x.startswith("- ") and x.endswith(":")]
    blank = [c for c in CORE_LINES if any(e.lower().startswith(c.lower()) for e in empty)]
    if setup == "setup: not started":
        notes.append('note: me/profile.md still says "setup: not started": update it now')
    elif setup == "setup: done" and len(blank) >= 2:
        notes.append('note: me/profile.md says "setup: done" but these core lines are still empty (%s): '
                     'make it "setup: in progress (next: ...)"' % ", ".join(blank))
    if os.path.isfile(os.path.join(jobs, "applications.csv")):
        try:
            with open(os.path.join(jobs, "STATUS.md"), encoding="utf-8") as f:
                body = [x for x in f.read().splitlines() if x.strip() and not x.startswith("#")]
        except OSError:
            body = []
        if not body:
            notes.append("note: jobs/STATUS.md is empty: write it before you reply")
    return "\n".join(notes) or None


def main():
    console_safe()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("variant", nargs="?", help="variant JSON with overrides for one application")
    ap.add_argument("--base", default=DEFAULT_BASE, help="base CV JSON (default: me/cv.json)")
    ap.add_argument("--open", action="store_true", help="after building, open the PDF on screen (best effort)")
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
    text_dir = text_dir_for(a.base)
    os.makedirs(text_dir, exist_ok=True)
    with open(os.path.join(text_dir, stem + ".txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(build_txt(cv))
    print(pdf)
    print(f"pages: {pages}" + ("  (aim for one full page, two at most)" if pages > 1 else ""))
    note = profile_note(a.base)
    if note:
        print(note)
    print(where_line(pdf))
    if a.open:
        report_open(pdf)


if __name__ == "__main__":
    main()
