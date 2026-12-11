"""Tests for the kit scripts. Plain Python, no pytest. Run from any folder:

    python3 kit/tests/run.py            # all tests
    python3 kit/tests/run.py font tracker   # only tests whose name contains one of these words
    python3 kit/tests/run.py --write-manifest   # rewrite kit/MANIFEST (the list of kit files, see update.sh)

Needs the two packages in requirements.txt (reportlab, pypdf). Everything is built in temporary
folders; nothing is written into me/, jobs/ or examples/. Prints one line per test and exits with
0 only if every test passed.
"""
import contextlib
import copy
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SCRIPTS = os.path.join(ROOT, "kit", "scripts")
MAYA = os.path.join(ROOT, "examples", "maya")
sys.path.insert(0, SCRIPTS)

for _pkg in ("reportlab", "pypdf"):
    try:
        __import__(_pkg)
    except ModuleNotFoundError:
        sys.exit(f"The Python package {_pkg} is not installed. Run: pip install -r requirements.txt")
    except ImportError as _e:
        sys.exit(f"{_pkg} is installed but does not work with this Python: {_e}")

import cv  # noqa: E402
import check  # noqa: E402
import facts  # noqa: E402

TESTS = []
EPOCH = "1767268800"  # SOURCE_DATE_EPOCH for reproducible builds (also used to build the examples)


def test(fn):
    TESTS.append(fn)
    return fn


class Skip(Exception):
    pass


# ---------- helpers ----------

def run(script, *args, cwd=None, env=None):
    """Run one of the scripts like a user would. Returns (exit code, stdout, stderr)."""
    e = dict(os.environ, PYTHONIOENCODING="utf-8", SOURCE_DATE_EPOCH=EPOCH, LUCKY_BREAK_NO_OPEN="1")
    e.update(env or {})
    e = {k: v for k, v in e.items() if v is not None}  # env={"X": None} removes X
    p = subprocess.run([sys.executable, os.path.join(SCRIPTS, script)] + [str(a) for a in args], cwd=cwd, env=e,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.returncode, p.stdout.decode("utf-8", "replace"), p.stderr.decode("utf-8", "replace")


def ok(cond, msg):
    if not cond:
        raise AssertionError(msg)


def base_cv(**over):
    cv_ = {
        "name": "Test Person",
        "headline": "Backend Engineer",
        "contact": [["Lisbon, Portugal", "test@example.com", "linkedin.com/in/test-example"]],
        "summary": "Engineer who builds boring, reliable services.",
        "experience": {"order": ["a", "b"], "compact": [], "items": {
            "a": {"title": "Engineer, Acme", "when": "2020 to 2024", "bullets": ["Built **an API** used by 3 teams."]},
            "b": {"title": "Developer, Beta", "when": "2016 to 2020", "bullets": ["Shipped a [site](example.com/x)."]},
        }},
        "projects": {"order": [], "items": {}},
        "skills": [["Backend", "Python, SQL"]],
        "education": ["BSc Computer Science"],
        "page": "A4",
    }
    cv_.update(over)
    return cv_


class Work:
    """A temporary folder shaped like a user's repo: me/cv.json in, jobs/cv/pdf out."""

    def __init__(self, cv_dict=None):
        self.tmp = tempfile.mkdtemp(prefix="lb-test-")
        self.base = os.path.join(self.tmp, "me", "cv.json")
        self.pdf_dir = os.path.join(self.tmp, "jobs", "cv", "pdf")
        os.makedirs(os.path.dirname(self.base))
        if cv_dict is not None:
            self.write(self.base, cv_dict)

    def write(self, path, data):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(data if isinstance(data, str) else json.dumps(data, ensure_ascii=False, indent=1))
        return path

    def variant(self, data, name="variant.json"):
        return self.write(os.path.join(self.tmp, "jobs", "cv", name), data)

    def build(self, variant=None):
        return run("cv.py", "--base", self.base, *([variant] if variant else []))

    def check(self, variant=None):
        return run("check.py", "--base", self.base, *([variant] if variant else []))

    def stem(self, name=None):
        if name is None:
            with open(self.base, encoding="utf-8") as f:
                name = cv.output_stem(json.load(f))
        return os.path.join(self.pdf_dir, name)

    def text(self, name=None):
        return check.pdf_text(self.stem(name) + ".pdf")

    def txt(self, name=None):
        stem = os.path.basename(self.stem(name))
        with open(os.path.join(self.tmp, "jobs", "cv", "text", stem + ".txt"), encoding="utf-8") as f:
            return f.read()

    def pages(self, name=None):
        from pypdf import PdfReader
        return len(PdfReader(self.stem(name) + ".pdf").pages)

    def done(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


def built(cv_dict, variant=None):
    w = Work(cv_dict)
    rc, out, err = w.build(variant)
    ok(rc == 0, f"build failed: {out} {err}")
    return w


def same_output(committed, fresh, label):
    """The .txt must match byte for byte; a PDF by its text (its bytes differ between reportlab versions)."""
    if committed.endswith(".pdf"):
        ok(check.pdf_text(committed) == check.pdf_text(fresh), f"{label} is stale: run cv.py again and commit it")
    else:
        with open(committed, "rb") as fa, open(fresh, "rb") as fb:
            ok(fa.read() == fb.read(), f"{label} is stale: run cv.py again and commit it")


def words(text):
    return " ".join(text.split())


# ---------- Maya example ----------

@test
def maya_build_and_check_pass():
    tmp = tempfile.mkdtemp(prefix="lb-maya-")
    try:
        shutil.copytree(MAYA, os.path.join(tmp, "maya"))
        base = os.path.join(tmp, "maya", "me", "cv.json")
        variant = os.path.join(tmp, "maya", "jobs", "cv", "tidewater.json")
        rc, out, err = run("cv.py", "--base", base, variant)
        ok(rc == 0 and "pages: 1" in out, f"build: {out} {err}")
        rc, out, err = run("check.py", "--base", base, variant)
        ok(rc == 0 and "RESULT: pass" in out, f"check: {out} {err}")
        rc, out, err = run("cv.py", "--base", base)
        ok(rc == 0, f"base build: {out} {err}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def maya_outputs_in_repo_are_current():
    """The committed example PDFs and text copies match a fresh build (made with SOURCE_DATE_EPOCH=1767268800)."""
    tmp = tempfile.mkdtemp(prefix="lb-maya-")
    try:
        shutil.copytree(MAYA, os.path.join(tmp, "maya"))
        base = os.path.join(tmp, "maya", "me", "cv.json")
        variant = os.path.join(tmp, "maya", "jobs", "cv", "tidewater.json")
        run("cv.py", "--base", base, variant)
        run("cv.py", "--base", base)
        for name in ("Maya_Ortiz_CV.txt", "Maya_Ortiz_CV_Tidewater.txt", "Maya_Ortiz_CV.pdf", "Maya_Ortiz_CV_Tidewater.pdf"):
            sub = "text" if name.endswith(".txt") else "pdf"
            a = os.path.join(MAYA, "jobs", "cv", sub, name)
            b = os.path.join(tmp, "maya", "jobs", "cv", sub, name)
            same_output(a, b, f"{name} in examples/maya")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def other_examples_build_check_and_are_current():
    """Lucia, Claire and Jonas: build + check pass, and the committed outputs match a fresh build."""
    cases = [("lucia", "torrealta", "Lucia_Fernandez_CV"), ("claire", "helianthe", "Claire_Lefevre_CV"),
             ("jonas", "falkenau", "Jonas_Keller_CV")]
    for name, company, out in cases:
        src = os.path.join(ROOT, "examples", name)
        tmp = tempfile.mkdtemp(prefix=f"lb-{name}-")
        try:
            shutil.copytree(src, os.path.join(tmp, name))
            base = os.path.join(tmp, name, "me", "cv.json")
            variant = os.path.join(tmp, name, "jobs", "cv", company + ".json")
            rc, o, err = run("cv.py", "--base", base, variant)
            ok(rc == 0 and "pages: 1" in o, f"{name} variant build: {o} {err}")
            rc, o, err = run("check.py", "--base", base, variant)
            ok(rc == 0 and "RESULT: pass" in o, f"{name} check: {o} {err}")
            rc, o, err = run("cv.py", "--base", base)
            ok(rc == 0 and "pages: 1" in o, f"{name} base build: {o} {err}")
            rc, o, err = run("facts.py", "--bank", os.path.join(src, "me", "facts.md"), "--lint")
            ok(rc == 0 and "9 facts checked" in o, f"{name} facts lint: {o} {err}")
            for stem in (out, out + "_" + company.capitalize()):
                for ext in (".txt", ".pdf"):
                    sub = "text" if ext == ".txt" else "pdf"
                    a = os.path.join(src, "jobs", "cv", sub, stem + ext)
                    b = os.path.join(tmp, name, "jobs", "cv", sub, stem + ext)
                    same_output(a, b, f"{stem + ext} in examples/{name}")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


@test
def build_is_reproducible_with_source_date_epoch():
    w = built(base_cv())  # run() sets SOURCE_DATE_EPOCH
    try:
        with open(w.stem("Test_Person_CV") + ".pdf", "rb") as f:
            first = f.read()
        w.build()
        with open(w.stem("Test_Person_CV") + ".pdf", "rb") as f:
            ok(f.read() == first, "two builds of the same CV differ")
        ok(b"D:2026" in first, "SOURCE_DATE_EPOCH not honoured")
    finally:
        w.done()


@test
def build_without_epoch_carries_todays_date():
    import datetime
    w = Work(base_cv())
    try:
        rc, out, err = run("cv.py", "--base", w.base, env={"SOURCE_DATE_EPOCH": None})
        ok(rc == 0, err)
        with open(w.stem("Test_Person_CV") + ".pdf", "rb") as f:
            data = f.read()
        ok(b"D:2000" not in data, "PDF is stamped with the fixed year 2000")
        years = {datetime.date.today().year, datetime.datetime.now(datetime.timezone.utc).year}
        ok(any(f"D:{y}".encode() in data for y in years), "PDF does not carry today's date")
    finally:
        w.done()


# ---------- languages ----------

@test
def language_headings():
    for lang, heads in cv.LANGS.items():
        w = built(base_cv(lang=lang, projects={"order": ["p"], "items": {"p": {"title": "Proj", "bullets": ["x"]}}}))
        try:
            text, txt = w.text(), w.txt()
            for key in ("summary", "experience", "projects", "skills", "education"):
                ok(heads[key].upper() in text, f"{lang}: {heads[key].upper()} not in the PDF")
                ok(heads[key].upper() in txt, f"{lang}: {heads[key].upper()} not in the .txt")
            rc, out, err = w.check()
            ok(rc == 0, f"{lang}: check failed: {out}")
        finally:
            w.done()
    ok(set(cv.LANGS) >= {"en", "es", "fr", "de", "it", "pt", "nl"}, "en, es, fr, de, it, pt, nl must exist")


@test
def language_accented_headings_and_earlier_roles():
    c = base_cv(lang="fr")
    c["experience"]["compact"] = ["b"]
    w = built(c)
    try:
        ok("EXPÉRIENCE PROFESSIONNELLE" in w.text(), "accented heading not uppercased correctly")
        ok(cv.LANGS["fr"]["compact"] in w.text() and cv.LANGS["fr"]["compact"] in w.txt(), "earlier roles label missing")
        rc, out, err = w.check()
        ok(rc == 0, out)
    finally:
        w.done()


@test
def french_labels_get_a_space_before_the_colon():
    c = base_cv(lang="fr", skills=[["Outils", "Python, SQL"]])
    c["experience"]["compact"] = ["b"]
    w = built(c)
    try:
        text, txt = words(w.text()), w.txt()
        ok("Outils : Python" in text and "Outils : Python" in txt, text)
        ok("Developer, Beta, 2016 to 2020 : Shipped" in text and "Beta, 2016 to 2020 : Shipped" in txt, text)
    finally:
        w.done()
    w = built(base_cv(skills=[["Tools", "Python"]]))
    try:
        ok("Tools: Python" in words(w.text()) and "Tools: Python" in w.txt(), "English keeps the colon tight")
    finally:
        w.done()


@test
def new_languages_have_their_conventional_headings():
    want = {"it": ("PROFILO", "ESPERIENZA PROFESSIONALE", "ISTRUZIONE E FORMAZIONE"),
            "pt": ("PERFIL", "EXPERIÊNCIA PROFISSIONAL", "FORMAÇÃO"),
            "nl": ("PROFIEL", "WERKERVARING", "OPLEIDING")}
    for lang, heads in want.items():
        ok(set(cv.LANGS[lang]) == set(cv.LANGS["en"]), f"{lang}: key set differs from English")
        c = base_cv(lang=lang, projects={"order": ["p"], "items": {"p": {"title": "Proj", "bullets": ["x"]}}})
        c["experience"]["compact"] = ["b"]
        w = built(c)
        try:
            for h in heads:
                ok(h in w.text() and h in w.txt(), f"{lang}: {h} missing")
            for key in ("summary", "experience", "projects", "skills", "education", "compact"):
                want = cv.LANGS[lang][key]
                want = want if key == "compact" else want.upper()
                ok(want in w.text() and want in w.txt(), f"{lang}: heading {key} ({want}) missing")
        finally:
            w.done()


@test
def open_flag_builds_and_exits_cleanly():
    w = Work(base_cv())
    try:
        rc, out, err = run("cv.py", "--base", w.base, "--open", env={"LUCKY_BREAK_NO_OPEN": "1"})
        ok(rc == 0 and os.path.exists(w.stem() + ".pdf"), (rc, out, err))
        ok(out.strip().splitlines()[-1] == "opened: no", f"last line should be 'opened: no': {out}")
        rc, out, err = run("cv.py", "--base", w.base)
        ok("opened:" not in out, "opened: is printed only with --open")
        ok(os.path.isdir(os.path.join(w.tmp, "jobs", "cv", "text")) and not any(
            f.endswith(".txt") for f in os.listdir(w.pdf_dir)), "text copies must not sit in the pdf folder")
    finally:
        w.done()


@test
def headings_key_overrides_lang():
    w = built(base_cv(lang="de", headings={"skills": "Technik"}))
    try:
        ok("TECHNIK" in w.text() and "KENNTNISSE" not in w.text() and "BERUFSERFAHRUNG" in w.text(), w.text())
        rc, out, err = w.check()
        ok(rc == 0, out)
    finally:
        w.done()


@test
def unknown_lang_falls_back_with_warning():
    w = Work(base_cv(lang="xx"))
    try:
        rc, out, err = w.build()
        ok(rc == 0 and "lang" in err and "English" in err, f"{rc} {err}")
        ok("EXPERIENCE" in w.text(), "should use English headings")
    finally:
        w.done()


# ---------- fonts ----------

@test
def font_fallback_other_scripts():
    samples = {"polish": ("Łukasz Żółć", "Zażółć gęślą jaźń"),
               "greek": ("Γιώργος Παπαδόπουλος",
                         "Καλημέρα κόσμε"),
               "cyrillic": ("Иван Петров", "Привет мир")}
    for label, (name, summary) in samples.items():
        w = built(base_cv(name=name, summary=summary, headline=summary))
        try:
            text = words(w.text())
            ok(name in text and summary in text, f"{label}: text did not extract back: {text[:120]}")
            with open(w.stem(cv.output_stem({"name": name})) + ".pdf", "rb") as f:
                ok(b"DejaVu" in f.read(), f"{label}: bundled font not used")
            rc, out, err = w.check()
            ok(rc == 0 and "RESULT: pass" in out, f"{label}: check failed: {out}")
        finally:
            w.done()


@test
def helvetica_kept_for_french_german_spanish():
    texts = ["Zoé Œuvre: cœur d'œuvre à Noël", "Jürgen Weiß: Straße, Größe, Ärger",
             "Iñigo Peña: ¿qué? ¡hola! año"]
    for t in texts:
        w = built(base_cv(name=t.split(":")[0], summary=t))
        try:
            with open(w.stem(cv.output_stem({"name": t.split(":")[0]})) + ".pdf", "rb") as f:
                ok(b"DejaVu" not in f.read() and b"Helvetica" in open(w.stem(cv.output_stem({"name": t.split(":")[0]})) + ".pdf", "rb").read(),
                   "should stay on Helvetica")
            ok(t in words(w.text()), f"did not extract back: {t}")
            rc, out, err = w.check()
            ok(rc == 0, out)
        finally:
            w.done()


@test
def cjk_without_font_fails_check():
    w = Work(base_cv(name="王小明", summary="你好世界"))
    try:
        rc, out, err = w.build()
        ok(rc == 0 and "Warning" in err and "font" in err, f"build should warn: {rc} {err}")
        rc, out, err = w.check()
        ok(rc == 1 and "王" in out and '"font"' in out and "RESULT: fix" in out, f"check should fail: {rc} {out}")
    finally:
        w.done()


@test
def own_font_key_wins():
    fonts = os.path.join(ROOT, "kit", "fonts")
    path = os.path.join(fonts, "DejaVuSans.ttf")
    w = built(base_cv(font={"regular": path}))  # even for plain Latin text
    try:
        with open(w.stem() + ".pdf", "rb") as f:
            ok(b"DejaVu" in f.read(), "own font not used")
        rc, out, err = w.check()
        ok(rc == 0, out)
    finally:
        w.done()


# ---------- layout edge cases ----------

@test
def education_object_stays_on_one_page():
    for edu in (["BSc Computer Science, Example University"],
                [{"title": "BSc Computer Science, Example University", "when": "2012 to 2015"}]):
        w = built(base_cv(education=edu))
        try:
            ok(w.pages() == 1, f"{edu!r} gave {w.pages()} pages")
            ok("EDUCATION" in w.text() and "Example University" in w.text(), "education missing")
        finally:
            w.done()


@test
def compact_role_edge_cases():
    c = base_cv()
    c["experience"]["order"] = ["a", "n1", "n2", "n3", "n4"]
    c["experience"]["compact"] = ["n1", "n2", "n3", "n4"]
    c["experience"]["items"].update({
        "n1": {"title": "Role One, Co"},                                    # nothing but a title
        "n2": {"title": "Role Two, Co", "summary": "did things"},           # no dates
        "n3": {"title": "Role Three, Co", "years": "2010 to 2012"},         # no text
        "n4": {"title": "Role Four, Co", "when": "2008", "bullets": ["**Bold** start of a bullet"]},
    })
    w = built(c)
    try:
        text, txt = words(w.text()), w.txt()
        ok("Role One, Co" in text and "Role One, Co," not in text and "Role One, Co:" not in text, text)
        ok("Role Two, Co: did things" in text, text)
        ok("Role Three, Co, 2010 to 2012" in text and "2012:" not in text, text)
        ok("Role Four, Co, 2008: Bold start of a bullet" in text, text)
        ok(", :" not in text and ", :" not in txt, "dangling separator")
        ok("- Role One, Co\n" in txt and "- Role Two, Co: did things" in txt, txt)
    finally:
        w.done()


@test
def txt_copy_has_no_markdown():
    c = base_cv(summary="A **bold** claim and a [link](example.com).", skills=[["**Core**", "Python **always**"]])
    c["experience"]["compact"] = ["b"]
    c["experience"]["items"]["b"]["bullets"] = ["**Strong** start"]
    w = built(c)
    try:
        txt = w.txt()
        ok("**" not in txt and "](" not in txt, txt)
        ok("A bold claim and a link." in txt and "Strong start" in txt, txt)
    finally:
        w.done()


@test
def library_use_and_bad_references():
    c = base_cv()
    c["experience"]["items"]["a"] = {"title": "Engineer, Acme", "when": "2020", "library": {"x": "Did X.", "y": "Did Y."},
                                     "use": ["y"]}
    w = built(c)
    try:
        ok("Did Y." in w.text() and "Did X." not in w.text(), "library use not honoured")
    finally:
        w.done()
    for label, edit, expect in [
        ("missing role id", lambda d: d["experience"]["order"].append("ghost"), "ghost"),
        ("missing library key", lambda d: d["experience"]["items"]["a"].update(library={"x": "X"}, use=["nope"]), "nope"),
    ]:
        d = base_cv()
        edit(d)
        w = Work(d)
        try:
            rc, out, err = w.build()
            ok(rc != 0 and expect in err and "Traceback" not in err, f"{label}: {rc} {err}")
        finally:
            w.done()


@test
def variant_pointing_at_missing_role_is_friendly():
    w = Work(base_cv())
    try:
        v = w.variant({"experience": {"order": ["a", "zzz"]}})
        rc, out, err = w.build(v)
        ok(rc != 0 and "zzz" in err and "Traceback" not in err, err)
    finally:
        w.done()


@test
def malformed_json_names_file_and_line():
    w = Work()
    try:
        w.write(w.base, '{\n  "name": "X",\n  "summary": "oops"\n  "skills": []\n}\n')
        rc, out, err = w.build()
        ok(rc != 0 and "cv.json" in err and "line 4" in err and "Traceback" not in err, err)
        w.write(w.base, "")
        rc, out, err = w.build()
        ok(rc != 0 and "empty" in err and "Traceback" not in err, err)
        rc, out, err = run("cv.py", "--base", os.path.join(w.tmp, "me", "nope.json"))
        ok(rc != 0 and "not found" in err.lower() and "Traceback" not in err, err)
        w.write(w.base, '﻿{"name": "Bom Person", "contact": [["a@example.com"]]}')  # Notepad BOM
        rc, out, err = w.build()
        ok(rc == 0, f"BOM file should load: {err}")
    finally:
        w.done()


@test
def template_cv_asks_for_setup():
    template = open(os.path.join(ROOT, "me", "cv.json"), encoding="utf-8").read()
    ok("TODO" in template, "me/cv.json in the repo must stay the unfilled template (name starts with TODO)")
    ok('"output"' not in template, 'the template must not set "output" (the file is named after the person)')
    rc, out, err = run("cv.py")
    ok(rc != 0 and "setup" in err and "Traceback" not in err, err)


@test
def missing_dependency_gives_one_line():
    saved = sys.modules.get("reportlab", "absent")
    sys.modules["reportlab"] = None  # makes "import reportlab" fail
    try:
        try:
            cv.require("reportlab")
        except SystemExit as e:
            ok("pip install -r requirements.txt" in str(e) and "reportlab" in str(e), str(e))
        else:
            raise AssertionError("no exit")
    finally:
        if saved == "absent":
            del sys.modules["reportlab"]
        else:
            sys.modules["reportlab"] = saved


@test
def installed_but_broken_dependency_says_why():
    real = cv.importlib.import_module

    def broken(name, *a):
        raise ImportError("reportlab requires 3.10+")
    cv.importlib.import_module = broken
    try:
        try:
            cv.require("reportlab")
        except SystemExit as e:
            msg = str(e)
            ok("installed but does not work" in msg and "requires 3.10+" in msg and "pip install" not in msg, msg)
        else:
            raise AssertionError("no exit")
    finally:
        cv.importlib.import_module = real


@test
def requirements_keep_python_39_on_reportlab_4():
    with open(os.path.join(ROOT, "requirements.txt"), encoding="utf-8") as f:
        text = f.read()
    ok('reportlab>=4,<5; python_version < "3.10"' in text and 'reportlab>=4; python_version >= "3.10"' in text, text)


# ---------- check.py ----------

@test
def check_fails_on_dash():
    for ch, label in (("—", "em dash"), ("–", "en dash"), ("’", "curly apostrophe")):
        w = built(base_cv(summary=f"Builds things {ch} and ships them."))
        try:
            rc, out, err = w.check()
            ok(rc == 1 and label in out, f"{label}: {rc} {out}")
        finally:
            w.done()


@test
def check_flags_german_quotes_accepts_guillemets():
    for ch in ("„", "‚", "“"):
        w = built(base_cv(summary=f"Er sagte {ch}Hallo und ging."))
        try:
            rc, out, err = w.check()
            ok(rc == 1 and ("quote" in out), f"{ch!r} not flagged: {out}")
        finally:
            w.done()
    w = built(base_cv(summary="«Bonjour», un projet"))
    try:
        rc, out, err = w.check()
        ok(rc == 0, out)
    finally:
        w.done()


@test
def check_contact_forms_and_accent_folding():
    # a contact given as one string, and as a Markdown link, both render and pass
    for contact in ("maya@example.com", [["Lisbon", "[Portfolio](https://maya.dev)", "maya@example.com"]],
                    ["Lisbon", "[maya.dev](https://maya.dev)"]):
        w = built(base_cv(contact=contact))
        try:
            ok("m | a | y" not in w.text(), "contact string split into characters")
            rc, out, err = w.check()
            ok(rc == 0 and "Contact in text: yes" in out, f"{contact!r}: {out}")
        finally:
            w.done()
    w = built(base_cv(summary="Gestión de proyectos"))
    try:
        v = w.variant({"output": "Test_Person_CV", "keywords": ["gestion de proyectos", "GESTIÓN"],
                       "criteria": [{"criterion": "Manages projects", "evidence": ["gestion de proyectos"]}]})
        rc, out, err = w.check(v)
        ok(rc == 0 and "2/2 present" in out and "[meets]" in out, out)
    finally:
        w.done()


@test
def invalid_cv_json_gives_one_line_not_a_traceback():
    cases = [
        ("contact: number", {"contact": 5}, "contact"),
        ("contact: mixed", {"contact": ["a@example.com", ["b"]]}, "contact"),
        ("section_order typo", {"section_order": ["summary", "experiance"]}, "experiance"),
        ("extra as text", {"extra": ["Languages: Spanish"]}, "extra"),
        ("extra lines as text", {"extra": [{"heading": "L", "lines": "Spanish"}]}, "lines"),
        ("font_size text", {"font_size": "big"}, "font_size"),
        ("accent name", {"accent": "blue"}, "accent"),
    ]
    for label, over, word in cases:
        w = Work(base_cv(**over))
        try:
            rc, out, err = w.build()
            ok(rc != 0 and word in err and "Traceback" not in err, f"{label}: {rc} {err}")
            if label == "section_order typo":
                ok("experience" in err, "should name the valid keys")
            rc, out, err = w.check()
            ok(rc != 0 and "Traceback" not in err, f"{label} (check): {err}")
        finally:
            w.done()


@test
def font_advice_names_the_script_not_arial():
    w = Work(base_cv(name="王小明"))
    try:
        rc, out, err = w.build()
        ok("Arial" not in err and "covers" in err and "Noto" in err, err)
    finally:
        w.done()


@test
def check_fails_on_missing_criterion_and_keyword():
    w = built(base_cv())
    try:
        good = w.variant({"output": "Test_Person_CV", "keywords": ["python"],
                          "criteria": [{"criterion": "Builds APIs", "evidence": ["built an api"]}]})
        rc, out, err = w.check(good)
        ok(rc == 0 and "[meets]" in out, out)
        bad = w.variant({"output": "Test_Person_CV", "keywords": ["rust"],
                         "criteria": [{"criterion": "Runs Kubernetes", "evidence": ["kubernetes operator"]}]},
                        "bad.json")
        rc, out, err = w.check(bad)
        ok(rc == 1 and "NO EVIDENCE" in out and "Missing" in out and "rust" in out, out)
    finally:
        w.done()


@test
def check_fails_on_three_pages():
    c = base_cv()
    c["experience"]["items"]["a"]["bullets"] = [f"Delivered result number {i} with a clear and measurable outcome for users."
                                                for i in range(170)]
    w = built(c)
    try:
        ok(w.pages() >= 3, f"expected 3+ pages, got {w.pages()}")
        rc, out, err = w.check()
        ok(rc == 1 and "over 2" in out, out)
    finally:
        w.done()


@test
def check_without_pdftotext_uses_pypdf():
    w = built(base_cv(lang="de"))
    which = check.shutil.which
    check.shutil.which = lambda *a, **k: None  # as if pdftotext were not installed
    buf = io.StringIO()
    argv = sys.argv
    try:
        sys.argv = ["check.py", "--base", w.base]
        text = check.pdf_text(w.stem() + ".pdf")
        ok("BERUFSERFAHRUNG" in text and "Test Person" in text, text)
        with contextlib.redirect_stdout(buf):
            rc = check.main()
        ok(rc == 0, buf.getvalue())
    finally:
        check.shutil.which = which
        sys.argv = argv
        w.done()


# ---------- facts.py ----------

BANK = os.path.join(MAYA, "me", "facts.md")


@test
def facts_search_show_lint():
    rc, out, err = run("facts.py", "--bank", BANK, "--file", os.path.join(MAYA, "jobs", "postings", "tidewater-data-platform.md"))
    ok(rc == 0 and "parcelwise-event-pipeline" in out.splitlines()[0], out)
    rc, out, err = run("facts.py", "--bank", BANK, "kafka", "streaming", "-k", "1")
    ok("parcelwise-event-pipeline" in out and len(out.strip().splitlines()) == 2, out)
    rc, out, err = run("facts.py", "--bank", BANK, "--show", "pg-backfill", "nope")
    ok("## pg-backfill" in out and "- status:" in out and "No fact with id nope" in out, out)
    rc, out, err = run("facts.py", "--bank", BANK, "--lint")
    ok(rc == 0 and "facts checked" in out, out)
    rc, out, err = run("facts.py", "--bank", BANK, "zzzqqq")
    ok("No matching facts" in out, out)
    rc, out, err = run("facts.py", "--bank", os.path.join(MAYA, "me", "none.md"), "x")
    ok(rc != 0 and "not found" in err.lower() and "Traceback" not in err, err)


@test
def facts_lint_finds_problems():
    tmp = tempfile.mkdtemp(prefix="lb-facts-")
    try:
        p = os.path.join(tmp, "facts.md")
        with open(p, "w", encoding="utf-8") as f:
            f.write("# Bank\n\n## good\n- when: 2020\n- where: X\n- tags: a\n- status: confirmed\n- fact: Did it.\n\n"
                    "## bad\n- fact: Only this.\n\n## good\n- when: 1\n- where: Y\n- tags: b\n- status: check\n- fact: Again.\n")
        rc, out, err = run("facts.py", "--bank", p, "--lint")
        ok("bad: missing when, where, tags, status" in out and "good: appears more than once" in out, out)
        with open(p, "w", encoding="utf-8") as f:
            f.write("")
        rc, out, err = run("facts.py", "--bank", p, "--lint")
        ok(rc == 0 and "0 facts" in out, out)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def facts_tokens_and_languages():
    t = facts.tokens
    ok(t("C++ and C# with node.js, Node.JS, R") == ["c++", "c#", "nodejs", "nodejs", "r"], t("C++ and C# with node.js, Node.JS, R"))
    ok(t("Expérience avec l’équipe d’Azure") == ["experience", "equipe", "azure"], t("Expérience avec l’équipe d’Azure"))
    ok(t("Straße Größe") == ["strasse", "grosse"], t("Straße Größe"))
    ok(t("Formación y experiencia en Python") == ["formacion", "experiencia", "python"], t("Formación y experiencia en Python"))
    ok(t("Wir suchen eine Entwicklerin für die Plattform") == ["suchen", "entwicklerin", "plattform"],
       t("Wir suchen eine Entwicklerin für die Plattform"))
    ok(t("Nous recherchons un ingénieur pour le projet") == ["recherchons", "ingenieur", "projet"],
       t("Nous recherchons un ingénieur pour le projet"))
    ok(t("Buscamos una ingeniera para el proyecto") == ["buscamos", "ingeniera", "proyecto"],
       t("Buscamos una ingeniera para el proyecto"))


@test
def facts_rank_in_other_languages():
    tmp = tempfile.mkdtemp(prefix="lb-facts-")
    try:
        p = os.path.join(tmp, "facts.md")
        with open(p, "w", encoding="utf-8") as f:
            f.write("## migracion\n- when: 2022\n- where: Acme\n- tags: bases de datos, postgresql\n- status: confirmed\n"
                    "- fact: Dirigí la migración de la base de datos a PostgreSQL.\n- cv: Migré la base de datos a PostgreSQL.\n\n"
                    "## equipo\n- when: 2021\n- where: Acme\n- tags: liderazgo\n- status: confirmed\n"
                    "- fact: Lideré el equipo de ocho personas en la oficina.\n")
        rc, out, err = run("facts.py", "--bank", p, "Buscamos experiencia en la migracion de bases de datos PostgreSQL")
        ok(out.splitlines()[0].split()[1] == "migracion", out)
        rc, out, err = run("facts.py", "--bank", p, "Führung", "des", "Teams")  # no match is fine, no crash
        ok(rc == 0, err)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------- tracker.py ----------

class Tracker:
    def __init__(self):
        self.dir = tempfile.mkdtemp(prefix="lb-jobs-")

    def __call__(self, *args):
        return run("tracker.py", *args, "--dir", self.dir)

    def rows(self, name="applications.csv"):
        import csv
        with open(os.path.join(self.dir, name), newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))


@test
def tracker_prospect_flow():
    t = Tracker()
    try:
        rc, out, err = t("prospect", "add", "--company", "Acme", "--role", "Engineer", "--link", "https://example.com/1",
                         "--priority", "1")
        ok(rc == 0 and "Added prospect" in out, out + err)
        rc, out, err = t("prospect", "add", "--company", "acme", "--role", "engineer")
        ok(rc != 0 and "Already tracked" in err, err)
        rc, out, err = t("prospect", "list")
        ok("Acme" in out and "Open" in out, out)
        rc, out, err = t("prospect", "set", "--company", "Acme")
        ok(rc != 0 and "--status" in err, "missing --status must be an error")
        ok(t.rows("prospects.csv")[0]["status"] == "Open", "status was blanked")
        rc, out, err = t("prospect", "set", "--company", "Acme", "--status", "Banana")
        ok(rc != 0 and "Banana" in err, err)
        rc, out, err = t("prospect", "set", "--company", "Acme", "--status", "Skipped")
        ok(rc == 0 and t.rows("prospects.csv")[0]["status"] == "Skipped", out + err)
        rc, out, err = t("prospect", "list")
        ok("Acme" not in out, "skipped prospects are hidden by default")
        rc, out, err = t("prospect", "list", "--all")
        ok("Acme" in out, out)
        rc, out, err = t("prospect", "add", "--company", "B", "--role", "r", "--cv", "x")
        ok(rc != 0 and "unrecognized" in err, "unused option must be an error")
        with open(os.path.join(t.dir, "prospects.csv"), "rb") as f:
            ok(b"\r" not in f.read(), "prospects.csv was written with carriage returns")
    finally:
        shutil.rmtree(t.dir, ignore_errors=True)


@test
def tracker_application_flow():
    t = Tracker()
    try:
        t("prospect", "add", "--company", "Acme", "--role", "Engineer", "--link", "https://example.com/1",
          "--location", "Remote")
        rc, out, err = t("add", "--company", "Acme", "--role", "Engineer", "--source", "Web", "--next", "Chase",
                         "--next-date", "2020-01-01", "--note", "sent")
        ok(rc == 0, out + err)
        row = t.rows()[0]
        ok(row["link"] == "https://example.com/1" and row["location"] == "Remote" and row["status"] == "Applied", row)
        ok(t.rows("prospects.csv")[0]["status"] == "Applied", "prospect should become Applied")
        rc, out, err = t("add", "--company", "ACME", "--role", "engineer")
        ok(rc != 0 and "Already in applications" in err, err)
        rc, out, err = t("update", "--company", "Acme", "--cv", "Acme_CV", "--location", "Lisbon", "--source", "Referral",
                         "--status", "First call", "--note", "call booked")
        ok(rc == 0 and "First call" in out, out + err)
        row = t.rows()[0]
        ok(row["cv_used"] == "Acme_CV" and row["location"] == "Lisbon" and row["source"] == "Referral"
           and row["status"] == "First call" and "call booked" in row["notes"] and "sent" in row["notes"], row)
        rc, out, err = t("due")
        ok("Acme" in out and "2020-01-01" in out, out)
        rc, out, err = t("list")
        ok("First call" in out, out)
        rc, out, err = t("summary")
        ok("First call" in out and "Open prospects" in out, out)
        rc, out, err = t("update", "--company", "Acme", "--status", "Banana")
        ok(rc != 0 and "Banana" in err, err)
        rc, out, err = t("update", "--company", "Nobody", "--status", "Offer")
        ok(rc != 0 and "No row for Nobody" in err, err)
        rc, out, err = t("update", "--company", "Acme", "--priority", "1")
        ok(rc != 0 and "unrecognized" in err, "unused option must be an error")
    finally:
        shutil.rmtree(t.dir, ignore_errors=True)


@test
def tracker_add_takes_the_day_it_was_sent():
    t = Tracker()
    try:
        rc, out, err = t("add", "--company", "Bix", "--role", "Cook", "--applied", "2026-12-08")
        ok(rc == 0 and t.rows()[0]["date_applied"] == "2026-12-08", out + err)
        rc, out, err = t("add", "--company", "Bax", "--role", "Cook", "--applied", "yesterday")
        ok(rc != 0 and "YYYY-MM-DD" in err, err)
    finally:
        shutil.rmtree(t.dir, ignore_errors=True)


@test
def tracker_dates_and_header_checks():
    t = Tracker()
    try:
        for bad in ("10/01/2027", "2027-13-01", "2027-1-5", "tomorrow"):
            rc, out, err = t("add", "--company", "A", "--role", "r", "--next-date", bad)
            ok(rc != 0 and "YYYY-MM-DD" in err and "Traceback" not in err, f"{bad}: {err}")
        ok(not os.path.exists(os.path.join(t.dir, "applications.csv")), "bad input must not create rows")
        t("add", "--company", "A", "--role", "r")
        rc, out, err = t("update", "--company", "A", "--next-date", "soon")
        ok(rc != 0 and "YYYY-MM-DD" in err, err)
        # a hand-edited file: BOM from Excel, accents, no header
        p = os.path.join(t.dir, "applications.csv")
        with open(p, "w", encoding="utf-8-sig", newline="") as f:
            f.write("date_applied,company,role,status\n2027-01-01,Café Étoile,Ingénieur,Applied\n")
        rc, out, err = t("list")
        ok(rc == 0 and "Café Étoile" in out, out + err)
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write("2027-01-01,Acme,Dev,Applied\n")
        rc, out, err = t("list")
        ok(rc != 0 and "header" in err, err)
    finally:
        shutil.rmtree(t.dir, ignore_errors=True)


@test
def tracker_spreadsheet_files():
    t = Tracker()
    p = os.path.join(t.dir, "applications.csv")
    head = "date_applied;company;role;status;last_update;next_step_date;Mi columna"
    try:
        # Excel in es/fr/de locales: semicolons, UTF-8 with BOM, a column of the person's own
        with open(p, "w", encoding="utf-8-sig", newline="") as f:
            f.write(head + "\n2027-01-01;Café;Engineer;Applied;2027-01-02;;mía\n2027-01-01;Café;Senior Engineer;Applied;;;\n"
                    "2020-01-01;Silent;Dev;Applied;;;\n;Nodates;Dev;Applied;;;\n")
        rc, out, err = t("list")
        ok(rc == 0 and "Café" in out, out + err)
        # exact role wins over substring
        rc, out, err = t("update", "--company", "Café", "--role", "Engineer", "--status", "First call")
        ok(rc == 0 and "Café / Engineer" in out, out + err)
        rc, out, err = t("add", "--company", "Neu", "--role", "Dev")
        ok(rc == 0, out + err)
        with open(p, encoding="utf-8") as f:
            text = f.read()
        first = text.splitlines()[0]
        ok("," not in first and first.startswith("date_applied;company;") and first.endswith(";Mi columna"), first)
        ok(all(line.count(";") == first.count(";") for line in text.splitlines()), "rows must keep the semicolons")
        import csv
        with open(p, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f, delimiter=";"))
        ok(rows[0]["Mi columna"] == "mía" and rows[0]["status"] == "First call", rows[0])
        ok(rows[1]["status"] == "Applied" and rows[-1]["company"] == "Neu", rows)
        # two roles that both contain the word still ask for --role
        rc, out, err = t("update", "--company", "Café", "--role", "Eng", "--status", "Offer")
        ok(rc != 0 and "2 rows" in err, err)
        # rows without any date are not "silent for 28+ days"
        rc, out, err = t("due")
        ok("Silent" in out and "Nodates" not in out, out)
    finally:
        shutil.rmtree(t.dir, ignore_errors=True)


@test
def tracker_old_windows_encoding_is_read():
    t = Tracker()
    p = os.path.join(t.dir, "applications.csv")
    try:
        with open(p, "wb") as f:
            f.write("date_applied,company,role,status\n2027-01-01,Café Étoile,Ingénieur,Applied\n".encode("cp1252"))
        rc, out, err = t("list")
        ok(rc == 0 and "Café Étoile" in out and "Windows" in err and "Traceback" not in err, out + err)
        rc, out, err = t("update", "--company", "Café Étoile", "--status", "Offer")
        ok(rc == 0, out + err)
        with open(p, encoding="utf-8") as f:  # saved back as UTF-8
            ok("Café Étoile" in f.read(), "not saved as UTF-8")
        with open(p, "wb") as f:  # bytes that are not valid in either encoding
            f.write(b"date_applied,company\n2027-01-01,Caf\x81\x8d\n")
        rc, out, err = t("list")
        ok(rc != 0 and "UTF-8" in err and "Traceback" not in err, err)
    finally:
        shutil.rmtree(t.dir, ignore_errors=True)


@test
def tracker_never_touches_real_jobs_folder():
    before = {}
    for name in ("applications.csv", "prospects.csv"):
        p = os.path.join(ROOT, "jobs", name)
        before[name] = open(p, "rb").read() if os.path.exists(p) else None
    t = Tracker()
    try:
        t("add", "--company", "Zed", "--role", "r")
    finally:
        shutil.rmtree(t.dir, ignore_errors=True)
    for name, data in before.items():
        p = os.path.join(ROOT, "jobs", name)
        ok((open(p, "rb").read() if os.path.exists(p) else None) == data, f"jobs/{name} changed")


# ---------- the start-up hook ----------

@test
def start_up_hook_is_a_plain_safe_echo():
    with open(os.path.join(ROOT, "hooks", "hooks.json"), encoding="utf-8") as f:
        data = json.load(f)
    events = data["hooks"]
    ok(list(events) == ["SessionStart"] and len(events["SessionStart"]) == 1, "exactly one SessionStart entry")
    inner = events["SessionStart"][0]["hooks"]
    ok(len(inner) == 1 and inner[0]["type"] == "command", "exactly one command hook")
    cmd = inner[0]["command"]
    ok(cmd.startswith("echo '") and cmd.endswith("'") and len(cmd) > 7, "the command must be echo '...'")
    text = cmd[len("echo '"):-1]
    bad = [c for c in text if c in "'\"$`\\%!&|<>;()" or ord(c) > 127]
    ok(not bad, f"characters not allowed in the hook text: {bad}")
    ok(len(text) < 900, "the hook text is too long")
    ok("me/profile.md" in text and "job-search/me/profile.md" in text, "the note must name both profile paths")
    ok("\u2014" not in text and "\u2013" not in text, "dashes")
    if os.name != "nt" and shutil.which("sh"):
        p = subprocess.run(["sh", "-c", cmd], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        ok(p.returncode == 0 and p.stdout.decode("utf-8").strip() == text, "sh prints the same text")


# ---------- update.sh and the kit manifest ----------

# The kit's own files. Same list as PATHS in kit/update.sh. me/ and jobs/ are the person's and never listed.
KIT_PATHS = ["kit", ".claude", ".claude-plugin", "hooks", ".github", "examples", "CLAUDE.md", "AGENTS.md", "README.md",
             "README.es.md", "README.fr.md", "README.de.md", "PRIVACY.md", "SECURITY.md", "CHANGELOG.md", "LICENSE", "requirements.txt",
             ".gitignore", ".gitattributes"]
MANIFEST = os.path.join(ROOT, "kit", "MANIFEST")


def kit_listing():
    """Kit files as they will be once committed: tracked plus untracked and not ignored, sorted."""
    p = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--"] + KIT_PATHS,
                       cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode != 0:
        return None
    files = {f for f in p.stdout.decode("utf-8").split("\0") if f and os.path.exists(os.path.join(ROOT, f))}
    return sorted(files | {"kit/MANIFEST"})


def write_manifest():
    listing = kit_listing()
    if listing is None:
        sys.exit("kit/MANIFEST is made from git ls-files: run this inside the git repository.")
    with open(MANIFEST, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(listing) + "\n")
    print(f"kit/MANIFEST: {len(listing)} files")


@test
def manifest_lists_the_kit_and_never_the_persons_files():
    with open(MANIFEST, encoding="utf-8") as f:
        lines = f.read().splitlines()
    ok(lines == sorted(set(lines)) and lines, "kit/MANIFEST must be sorted, without duplicates")
    for f in lines:
        ok(not f.startswith(("me/", "jobs/")) and not any(c.isspace() for c in f) and not f.startswith("/"), f"bad path: {f}")
    for f in ("kit/MANIFEST", "kit/update.sh", ".gitattributes", ".gitignore", "CLAUDE.md", "kit/scripts/cv.py"):
        ok(f in lines, f"{f} missing from kit/MANIFEST")
    ok(not any("__pycache__" in f for f in lines), "pycache listed")


@test
def manifest_is_up_to_date():
    if not shutil.which("git"):
        raise Skip("needs git")
    listing = kit_listing()
    if listing is None:
        raise Skip("not a git checkout")
    with open(MANIFEST, encoding="utf-8") as f:
        ok(f.read().splitlines() == listing,
           "kit/MANIFEST is out of date. Run: python3 kit/tests/run.py --write-manifest")


@test
def line_endings_are_pinned():
    with open(os.path.join(ROOT, ".gitattributes"), encoding="utf-8") as f:
        attrs = f.read()
    for rule in ("* text=auto eol=lf", "*.pdf binary", "*.ttf binary", "*.sh text eol=lf"):
        ok(rule in attrs, f".gitattributes lacks: {rule}")
    with open(os.path.join(ROOT, "kit", "update.sh"), "rb") as f:
        ok(b"\r" not in f.read(), "kit/update.sh has Windows line endings (sh cannot run it)")
    with open(os.path.join(ROOT, "kit", "fonts", "LICENSE-DejaVu.txt"), encoding="utf-8") as f:
        lic = f.read()
    ok("Tavmjong Bah" in lic and "Bitstream" in lic, "the DejaVu licence must include the Bitstream and Arev parts")


@test
def update_script():
    if not (shutil.which("sh") and shutil.which("git")) or os.name == "nt":
        raise Skip("needs sh and git (the update script is for macOS and Linux, or Git Bash)")
    tmp = tempfile.mkdtemp(prefix="lb-update-")
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.com", GIT_COMMITTER_NAME="t",
               GIT_COMMITTER_EMAIL="t@example.com")

    def git(cwd, *a):
        p = subprocess.run(["git", "-c", "commit.gpgsign=false"] + list(a), cwd=cwd, env=env,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        return p.returncode, p.stdout.decode("utf-8", "replace")

    def sh(cwd, *a, shell="sh"):
        p = subprocess.run([shell, os.path.join(cwd, "kit", "update.sh")] + list(a), cwd=cwd, env=env,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        return p.returncode, p.stdout.decode("utf-8", "replace")

    def put(root, rel, text):
        p = os.path.join(root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)

    def manifest(root, files):
        put(root, "kit/MANIFEST", "\n".join(sorted(files + ["kit/MANIFEST", "kit/update.sh"])) + "\n")

    def make(root, with_manifest=True):
        os.makedirs(root)
        put(root, "kit/playbook/a.md", "old\n")
        put(root, "kit/playbook/gone.md", "bye\n")
        put(root, "me/profile.md", "template\n")
        put(root, "jobs/applications.csv", "h\n")
        shutil.copy(os.path.join(ROOT, "kit", "update.sh"), os.path.join(root, "kit", "update.sh"))
        if with_manifest:
            manifest(root, ["kit/playbook/a.md", "kit/playbook/gone.md"])
        git(root, "init", "-q", "-b", "main")
        git(root, "add", "-A")
        git(root, "commit", "-qm", "init")

    try:
        up, user = os.path.join(tmp, "up"), os.path.join(tmp, "user")
        make(up)
        shutil.copytree(up, user)
        put(up, "kit/playbook/a.md", "new\n")
        put(up, "kit/playbook/added.md", "added\n")
        put(up, "README.es.md", "hola\n")
        put(up, ".github/workflows/ci.yml", "x\n")
        put(up, "me/profile.md", "UPSTREAM CHANGE\n")
        os.remove(os.path.join(up, "kit", "playbook", "gone.md"))
        manifest(up, ["kit/playbook/a.md", "kit/playbook/added.md", "README.es.md", ".github/workflows/ci.yml"])
        git(up, "add", "-A")
        git(up, "commit", "-qm", "up")

        # the person's own, committed: must survive. A file of theirs is also in the kit folder.
        mine = {".claude/skills/mine/SKILL.md": "my skill\n", ".claude/settings.json": "{}\n",
                ".github/dependabot.yml": "version: 2\n", "kit/playbook/mine.md": "my note\n",
                "me/profile.md": "my own words\n"}
        for rel, text in mine.items():
            put(user, rel, text)
        put(user, "kit/playbook/a.md", "edited by me\n")
        rc, out = sh(user, up)
        ok(rc != 0 and "uncommitted" in out, f"dirty kit must be refused: {rc} {out}")
        ok(not git(user, "remote")[1].strip(), "nothing should be saved by a refused run")
        git(user, "checkout", "kit/playbook/a.md")
        git(user, "add", "-A")
        git(user, "commit", "-qm", "my files")
        put(user, "kit/playbook/added.md", "an untracked note of mine\n")  # same name as a new kit file

        # a mistyped address: clear message, nothing saved, nothing changed
        rc, out = sh(user, os.path.join(tmp, "no-such-folder"))
        ok(rc != 0 and "Could not download the update" in out and "no-such-folder" in out, out)
        ok(not git(user, "remote")[1].strip(), "a failed download must not save the address")
        ok(not git(user, "diff", "--cached", "--name-only")[1].strip(), "nothing may be staged after a failure")

        sub = os.path.join(user, "kit", "playbook")  # works from a subfolder
        p = subprocess.run(["sh", "../update.sh", up], cwd=sub, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        out = p.stdout.decode("utf-8", "replace")
        ok(p.returncode == 0 and "Kit updated" in out, out)
        read = lambda rel: open(os.path.join(user, rel), encoding="utf-8").read()  # noqa: E731
        exists = lambda rel: os.path.exists(os.path.join(user, rel))  # noqa: E731
        ok(read("kit/playbook/a.md") == "new\n", "changed kit file")
        ok(read("README.es.md") == "hola\n" and exists(".github/workflows/ci.yml"), "docs and .github")
        ok(not exists("kit/playbook/gone.md") and "removed: kit/playbook/gone.md" in out, "listed in the old manifest only: must go")
        for rel, text in mine.items():
            ok(read(rel) == text, f"the person's file changed or was removed: {rel}")
        ok(read("kit/playbook/added.md") == "an untracked note of mine\n" and "kept yours" in out
           and "kit/playbook/added.md" in out, "an untracked file of the person's must not be overwritten: " + out)
        ok(read("jobs/applications.csv") == "h\n", "jobs/ must not change")
        ok(git(user, "remote", "get-url", "upstream")[1].strip() == up, "address not saved after success")
        ok("kit/MANIFEST" in git(user, "diff", "--cached", "--name-only")[1], "changes must be staged")

        # the saved address is used when none is given, and a new address replaces it
        os.remove(os.path.join(user, "kit", "playbook", "added.md"))
        git(user, "commit", "-qm", "updated")
        rc, out = sh(user)
        ok(rc == 0 and "Kit updated" in out, "saved address: " + out)
        git(user, "commit", "-qam", "again", "--allow-empty")
        up2 = os.path.join(tmp, "up2")
        shutil.copytree(up, up2)
        git(up2, "rm", "-q", "README.es.md")
        manifest(up2, ["kit/playbook/a.md", "kit/playbook/added.md", ".github/workflows/ci.yml"])
        git(up2, "add", "-A")
        git(up2, "commit", "-qm", "no es")
        rc, out = sh(user, up2, shell="dash" if shutil.which("dash") else "sh")  # POSIX sh, not bash
        ok(rc == 0 and "Kit updated" in out, out)
        ok(git(user, "remote", "get-url", "upstream")[1].strip() == up2, "remote url was not updated")
        ok(not exists("README.es.md") and exists(".claude/skills/mine/SKILL.md"), "deleted upstream goes, the person's stays")

        # a repo from before the manifest existed: nothing is removed, the candidates are listed
        old = os.path.join(tmp, "old")
        make(old, with_manifest=False)
        rc, out = sh(old, up)
        ok(rc == 0 and "Kit updated" in out and "not in the new kit" in out and "kit/playbook/gone.md" in out, out)
        ok(os.path.exists(os.path.join(old, "kit", "playbook", "gone.md")), "without an old manifest nothing is removed")
        ok(os.path.exists(os.path.join(old, "kit", "MANIFEST")), "the new manifest is installed")

        # an upstream that is not a release
        junk = os.path.join(tmp, "junk")
        make(junk, with_manifest=False)
        rc, out = sh(user, junk)
        ok(rc != 0 and "MANIFEST" in out, out)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def autocrlf_checkout_keeps_pdfs_and_script_intact():
    """A Windows-style clone (core.autocrlf=true) must not corrupt PDFs or give update.sh CRLF endings."""
    if not shutil.which("git"):
        raise Skip("needs git")
    if kit_listing() is None:
        raise Skip("not a git checkout")
    tmp = tempfile.mkdtemp(prefix="lb-crlf-")
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.com", GIT_COMMITTER_NAME="t",
               GIT_COMMITTER_EMAIL="t@example.com")
    git = lambda cwd, *a: subprocess.run(["git", "-c", "commit.gpgsign=false"] + list(a), cwd=cwd, env=env,  # noqa: E731
                                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=True)
    try:
        src = os.path.join(tmp, "src")
        os.makedirs(src)
        for rel in [".gitattributes", "kit/update.sh", "kit/MANIFEST", "examples/maya/jobs/cv/pdf/Maya_Ortiz_CV.pdf",
                    "examples/maya/jobs/cv/text/Maya_Ortiz_CV.txt", "kit/fonts/DejaVuSans.ttf"]:
            os.makedirs(os.path.dirname(os.path.join(src, rel)), exist_ok=True)
            shutil.copy(os.path.join(ROOT, rel), os.path.join(src, rel))
        git(src, "init", "-q", "-b", "main")
        git(src, "add", "-A")
        git(src, "commit", "-qm", "x")
        dst = os.path.join(tmp, "dst")
        git(tmp, "-c", "core.autocrlf=true", "clone", "-q", src, dst)
        for rel in ["kit/update.sh", "kit/MANIFEST", "examples/maya/jobs/cv/pdf/Maya_Ortiz_CV.pdf", "kit/fonts/DejaVuSans.ttf"]:
            with open(os.path.join(dst, rel), "rb") as a, open(os.path.join(ROOT, rel), "rb") as b:
                a, b = a.read(), b.read()
                if rel == "kit/update.sh" or rel == "kit/MANIFEST":
                    ok(b"\r" not in a, f"{rel} got CRLF endings in an autocrlf clone")
                else:
                    ok(a == b, f"{rel} was changed by an autocrlf clone")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------- install.py (the plugin route) ----------

INSTALL = os.path.join(SCRIPTS, "install.py")
BARE_TOP = ["CLAUDE.md", "AGENTS.md", "requirements.txt"]


def install(target, *args, script=INSTALL, path=None, extra_env=None):
    """Run install.py like a skill would. path replaces PATH when given. Returns (code, stdout, stderr)."""
    e = dict(os.environ, PYTHONIOENCODING="utf-8")
    if path is not None:
        e["PATH"] = path
    e.update(extra_env or {})
    p = subprocess.run([sys.executable, script, str(target)] + list(args), env=e,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.returncode, p.stdout.decode("utf-8", "replace").strip(), p.stderr.decode("utf-8", "replace").strip()


def snapshot(folder):
    """Every file under folder (except .git) as {relative path: bytes}."""
    out = {}
    for dirpath, dirs, files in os.walk(folder):
        dirs[:] = [d for d in dirs if d != ".git"]
        for fn in files:
            p = os.path.join(dirpath, fn)
            with open(p, "rb") as fh:
                out[os.path.relpath(p, folder).replace(os.sep, "/")] = fh.read()
    return out


def write_file(folder, rel, text):
    p = os.path.join(folder, *rel.split("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def read_file(folder, rel):
    with open(os.path.join(folder, *rel.split("/")), encoding="utf-8") as fh:
        return fh.read()


def make_source(tmp, name, version, manifest_extra=(), files=None):
    """A small stand-in kit (own install.py inside) so refresh tests can use two versions."""
    src = os.path.join(tmp, name)
    shutil.copytree(os.path.join(ROOT, "kit"), os.path.join(src, "kit"), ignore=shutil.ignore_patterns("__pycache__", "fonts"))
    for d in ("me", "jobs"):
        shutil.copytree(os.path.join(ROOT, d), os.path.join(src, d))
    for fn in BARE_TOP:
        shutil.copy(os.path.join(ROOT, fn), os.path.join(src, fn))
    for rel, text in (files or {}).items():
        write_file(src, rel, text)
    write_file(src, "kit/VERSION", version + "\n")
    with open(os.path.join(ROOT, "kit", "MANIFEST"), encoding="utf-8") as fh:
        lines = [ln for ln in fh.read().splitlines() if not ln.startswith("examples/") and "fonts/" not in ln]
    write_file(src, "kit/MANIFEST", "\n".join(sorted(set(lines) | set(manifest_extra))) + "\n")
    return src


@test
def install_sets_up_an_empty_folder():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        target = os.path.join(tmp, "work")
        os.makedirs(target)
        write_file(target, ".DS_Store", "x")
        write_file(target, ".claude/settings.local.json", "{}")
        code, out, err = install(target)
        ok(code == 0 and out.startswith("set up: lucky-break 0.4.0 in "), (code, out, err))
        snap = snapshot(target)
        for rel in ("CLAUDE.md", "AGENTS.md", "requirements.txt", "kit/scripts/cv.py", "kit/scripts/install.py",
                    "kit/playbook/cv.md", "kit/MANIFEST", "kit/fonts/DejaVuSans.ttf", "READ ME.txt",
                    ".gitignore", ".gitattributes", "me/profile.md", "me/facts.md", "me/source/.gitkeep",
                    "jobs/STATUS.md", "jobs/applications.csv", "jobs/cv/pdf/.gitkeep"):
            ok(rel in snap, f"{rel} missing after set-up")
        ok(snap["me/profile.md"] == open(os.path.join(ROOT, "me", "profile.md"), "rb").read(), "me/profile.md is the template")
        ok(read_file(target, "kit/VERSION").strip() == "0.4.0", "kit/VERSION")
        for rel in snap:
            ok(not rel.startswith((".claude/skills", ".claude-plugin", ".github", "examples", "hooks")) and rel not in ("LICENSE", "CHANGELOG.md")
               and not rel.startswith("README") and "__pycache__" not in rel, f"{rel} must not be copied")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_plugin_copy_top_level_is_tidy_and_has_a_read_me():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        code, out, err = install(tmp)
        ok(code == 0, (out, err))
        top = {n for n in os.listdir(tmp) if n != ".git"}
        want = {"CLAUDE.md", "AGENTS.md", "requirements.txt", "READ ME.txt", "kit", "me", "jobs", ".gitignore", ".gitattributes"}
        ok(top == want, f"top level: {sorted(top)}")
        text = read_file(tmp, "READ ME.txt")
        lines = [ln for ln in text.splitlines() if ln.strip()]
        ok(4 <= len(lines) <= 6 and "\u2014" not in text and "\u2013" not in text, text)
        ok("jobs" in text and "pdf" in text and "copy" in text, text)
        ok("READ ME.txt" not in read_file(tmp, "kit/MANIFEST"), "READ ME.txt is generated, not listed")
        write_file(tmp, "READ ME.txt", "changed\n")
        os.remove(os.path.join(tmp, "kit", "VERSION"))
        write_file(tmp, "kit/VERSION", "0.0.1\n")
        code, out, _ = install(tmp)
        ok(out.startswith("updated: 0.0.1"), out)
        ok(read_file(tmp, "READ ME.txt") == text, "an update refreshes READ ME.txt")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_refresh_removes_an_old_examples_folder_but_keeps_the_persons_files():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        target = os.path.join(tmp, "work")
        install(target)
        listed = ["examples/maya/me/profile.md", "examples/maya/jobs/cv/pdf/a.pdf", "examples/lucia/me/facts.md"]
        for rel in listed:
            write_file(target, rel, "old example\n")
        write_file(target, "examples/maya/me/mine.md", "added by the person\n")
        with open(os.path.join(target, "kit", "MANIFEST"), "a", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(listed) + "\n")
        write_file(target, "kit/VERSION", "0.0.1\n")
        before = {k: v for k, v in snapshot(target).items() if k.startswith(("me/", "jobs/"))}
        code, out, err = install(target)
        ok(code == 0 and out.startswith("updated: 0.0.1"), (out, err))
        for rel in listed:
            ok(not os.path.exists(os.path.join(target, *rel.split("/"))), f"{rel} stayed")
        ok(read_file(target, "examples/maya/me/mine.md") == "added by the person\n", "a person's file under examples/ was removed")
        ok(not os.path.exists(os.path.join(target, "examples", "lucia")), "an emptied examples folder stayed")
        ok({k: v for k, v in snapshot(target).items() if k.startswith(("me/", "jobs/"))} == before, "me/ or jobs/ changed")
        # with nothing of the person's inside, the whole folder goes
        other = os.path.join(tmp, "other")
        install(other)
        write_file(other, "examples/maya/me/profile.md", "old\n")
        with open(os.path.join(other, "kit", "MANIFEST"), "a", encoding="utf-8", newline="\n") as fh:
            fh.write("examples/maya/me/profile.md\nexamples/../../victim.txt\n")
        write_file(other, "kit/VERSION", "0.0.1\n")
        install(other)
        ok(not os.path.exists(os.path.join(other, "examples")), "an empty examples folder stayed")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def template_route_keeps_examples_and_gets_no_read_me():
    ok(os.path.isfile(os.path.join(ROOT, "examples", "maya", "me", "cv.json")), "the template keeps its examples")
    ok(any(ln.startswith("examples/maya/") for ln in read_file(ROOT, "kit/MANIFEST").splitlines()), "update.sh needs examples in the manifest")
    ok(not os.path.exists(os.path.join(ROOT, "READ ME.txt")), "the template has no READ ME.txt")
    code, out, _ = install(ROOT)
    ok(code == 0 and "this folder is the kit" in out, out)
    ok(not os.path.exists(os.path.join(ROOT, "READ ME.txt")), "install.py wrote into the template")


@test
def skills_find_the_examples_in_both_routes():
    import re as _re
    for name in ("setup", "apply", "cv", "scout", "prep"):
        text = read_file(ROOT, f".claude/skills/{name}/SKILL.md")
        for m in _re.finditer(r"examples/", text):
            ok(text[max(0, m.start() - 30):m.start()].endswith("${CLAUDE_SKILL_DIR}/../../../"), f"{name}: examples/ needs the skill-dir prefix")
        para = text[text.index("**Folder first.**"):].split("\n\n")[0]
        ok("examples" not in para, f"{name}: a plugin copy has no examples to copy")
    ok("offered: regular search" in read_file(ROOT, ".claude/skills/scout/SKILL.md"), "scout: the regular-search offer")
    ok("regular search" in read_file(ROOT, "CLAUDE.md") and "regular-search" in read_file(ROOT, ".claude/skills/setup/SKILL.md"), "offer triggers")


@test
def install_is_idempotent():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        install(tmp)
        write_file(tmp, "me/profile.md", "my own profile\n")
        before = snapshot(tmp)
        code, out, _ = install(tmp)
        ok(code == 0 and out == "ok: up to date (0.4.0)", (code, out))
        ok(snapshot(tmp) == before, "a second run changed files")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_not_empty_uses_a_job_search_subfolder():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        write_file(tmp, "notes/todo.txt", "buy milk\n")
        write_file(tmp, "My CV.pdf", "x")
        before = snapshot(tmp)
        code, out, _ = install(tmp)
        lines = out.splitlines()
        ok(code == 0 and "NOT_EMPTY" not in out and lines[-1].startswith("USE_SUBFOLDER: job-search"), (code, out))
        ok("found documents: My CV.pdf" in out, out)
        snap = snapshot(tmp)
        for rel, data in before.items():
            ok(snap.get(rel) == data, f"{rel} was touched")
        for rel in ("job-search/CLAUDE.md", "job-search/me/profile.md", "job-search/kit/VERSION"):
            ok(rel in snap, f"{rel} missing")
        ok(not any(r in snap for r in ("AGENTS.md", "me/profile.md", "kit/VERSION")), "kit leaked into the opened folder")
        note = read_file(tmp, "CLAUDE.md")
        ok("job-search/CLAUDE.md" in note and len(note.split()) < 90, "pointer note missing or long")
        code, out, _ = install(tmp)
        ok(code == 0 and out.splitlines()[-1].startswith("USE_SUBFOLDER"), "second run")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_not_empty_stops_only_when_job_search_is_taken():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        write_file(tmp, "job-search/holiday.xyz", "x\n")
        before = snapshot(tmp)
        code, out, _ = install(tmp)
        ok(code == 3 and out.startswith("NOT_EMPTY:") and snapshot(tmp) == before, (code, out))
        os.remove(os.path.join(tmp, "job-search", "holiday.xyz"))
        code, out, _ = install(tmp)
        ok(code == 0 and "USE_SUBFOLDER" in out, (code, out))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_here_never_overwrites():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        write_file(tmp, "notes/todo.txt", "buy milk\n")
        write_file(tmp, "me/facts.md", "mine\n")
        write_file(tmp, "requirements.txt", "mine\n")
        write_file(tmp, ".gitignore", "mine\n")
        write_file(tmp, "kit/scripts/cv.py", "mine\n")
        code, out, err = install(tmp, "--here")
        ok(code == 0 and out.startswith("set up:"), (code, out, err))
        for rel, want in (("notes/todo.txt", "buy milk\n"), ("me/facts.md", "mine\n"), ("requirements.txt", "mine\n"),
                          (".gitignore", "mine\n"), ("kit/scripts/cv.py", "mine\n")):
            ok(read_file(tmp, rel) == want, f"{rel} was overwritten")
        ok(os.path.exists(os.path.join(tmp, "me", "profile.md")) and os.path.exists(os.path.join(tmp, "CLAUDE.md")), "kit not added")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_refuses_a_folder_with_its_own_claude_md():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        for name in ("CLAUDE.md", "AGENTS.md"):
            folder = os.path.join(tmp, name)
            write_file(folder, name, "their rules\n")
            before = snapshot(folder)
            code, out, _ = install(folder, "--here")
            ok(code == 4 and out.startswith("HAS_CLAUDE_MD:"), (code, out))
            ok(snapshot(folder) == before, "files changed")
            code, out, _ = install(folder)
            ok(code == 0 and "USE_SUBFOLDER" in out and read_file(folder, name) == "their rules\n", "without --here: subfolder")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_in_the_kit_folder_or_a_template_copy_is_a_no_op():
    code, out, _ = install(ROOT)
    ok(code == 0 and out == "ok: this folder is the kit", (code, out))
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        write_file(tmp, ".claude/skills/setup/SKILL.md", "x\n")
        write_file(tmp, "me/profile.md", "mine\n")
        before = snapshot(tmp)
        code, out, _ = install(tmp)
        ok(code == 0 and "template copy" in out and "update.sh" in out and "\n" not in out, (code, out))
        ok(snapshot(tmp) == before, "a template copy was changed")
        code, out, _ = install(tmp, "--here")
        ok(code == 0 and snapshot(tmp) == before, "a template copy was changed with --here")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_refresh_keeps_the_persons_files():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        old = make_source(tmp, "old", "0.2.9", manifest_extra=["kit/gone.txt"], files={"kit/gone.txt": "old\n"})
        new = make_source(tmp, "new", "0.3.9", files={"kit/playbook/cv.md": "NEW PLAYBOOK\n"})
        target = os.path.join(tmp, "work")
        code, out, err = install(target, script=os.path.join(old, "kit", "scripts", "install.py"))
        ok(code == 0 and out.startswith("set up: lucky-break 0.2.9"), (code, out, err))
        ok(os.path.exists(os.path.join(target, "kit", "gone.txt")), "old file installed")
        write_file(target, "me/profile.md", "my profile\n")
        write_file(target, "me/facts.md", "my facts\n")
        write_file(target, "jobs/cv/acme.json", "{}\n")
        write_file(target, "jobs/STATUS.md", "my status\n")
        write_file(target, "kit/mine.txt", "added by the person\n")
        write_file(target, "kit/playbook/cv.md", "edited by the person\n")
        keep = {k: v for k, v in snapshot(target).items() if k.startswith(("me/", "jobs/"))}
        code, out, err = install(target, script=os.path.join(new, "kit", "scripts", "install.py"))
        ok(code == 0 and out == "updated: 0.2.9 -> 0.3.9", (code, out, err))
        ok({k: v for k, v in snapshot(target).items() if k.startswith(("me/", "jobs/"))} == keep, "me/ or jobs/ changed")
        ok(read_file(target, "kit/mine.txt") == "added by the person\n", "a person's file in kit/ was removed")
        ok(not os.path.exists(os.path.join(target, "kit", "gone.txt")), "a dropped kit file stayed")
        ok(read_file(target, "kit/playbook/cv.md") == "NEW PLAYBOOK\n", "a changed kit file was not updated")
        ok(read_file(target, "kit/VERSION").strip() == "0.3.9", "version not updated")
        code, out, _ = install(target, script=os.path.join(new, "kit", "scripts", "install.py"))
        ok(out == "ok: up to date (0.3.9)", out)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_ignorable_entries_count_as_empty():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        for name in (".claude",):
            os.makedirs(os.path.join(tmp, name))
        for name in (".DS_Store", "Thumbs.db", "desktop.ini"):
            write_file(tmp, name, "x")
        write_file(tmp, ".claude/settings.local.json", "{}")
        code, out, err = install(tmp)
        ok(code == 0 and out.startswith("set up:"), (code, out, err))
        other = os.path.join(tmp, "other")
        write_file(other, ".claude/commands/x.md", "x\n")
        code, out, _ = install(other)
        ok(code == 0 and read_file(other, ".claude/commands/x.md") == "x\n", "anything under .claude still counts as empty")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_works_without_git_and_sets_up_git_when_present():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        nogit = os.path.join(tmp, "nogit")
        code, out, err = install(nogit, path=tmp)  # PATH has no git
        ok(code == 0 and out.startswith("set up:"), (code, out, err))
        ok(not os.path.exists(os.path.join(nogit, ".git")), "git folder made without git")
        if shutil.which("git"):
            withgit = os.path.join(tmp, "withgit")
            iso = {"HOME": tmp, "USERPROFILE": tmp, "GIT_CONFIG_GLOBAL": os.path.join(tmp, "nogitconfig"), "GIT_CONFIG_NOSYSTEM": "1"}
            code, out, err = install(withgit, extra_env=iso)
            ok(code == 0, (code, out, err))
            ok(os.path.isdir(os.path.join(withgit, ".git")), "git init not run")
            name = subprocess.run(["git", "config", "user.name"], cwd=withgit, env=dict(os.environ, **iso),
                                  stdout=subprocess.PIPE).stdout.decode().strip()
            ok(name == "lucky-break", f"user.name is {name!r}")
            ok(subprocess.run(["git", "status", "--short"], cwd=withgit, env=dict(os.environ, **iso),
                              stdout=subprocess.PIPE).returncode == 0, "git status fails")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_gives_friendly_errors():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        write_file(tmp, "afile", "x")
        code, out, err = install(os.path.join(tmp, "afile"))
        ok(code == 2 and err.startswith("error:") and "Traceback" not in err, (code, err))
        code, out, err = install(tmp, "--bogus")
        ok(code == 2 and "usage" in err, (code, err))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_sets_up_around_a_cv_and_claude_settings():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        write_file(tmp, ".claude/settings.json", "{}\n")
        with open(os.path.join(tmp, "My CV.PDF"), "wb") as fh:
            fh.write(b"%PDF-1.4 old cv\n")
        write_file(tmp, "my-resume.txt", "n\n")
        code, out, err = install(tmp)
        ok(code == 0 and out.startswith("set up:") and "found documents: My CV.PDF, my-resume.txt" in out, (code, out, err))
        with open(os.path.join(tmp, "My CV.PDF"), "rb") as fh:
            ok(fh.read() == b"%PDF-1.4 old cv\n", "the CV was touched")
        ok(read_file(tmp, ".claude/settings.json") == "{}\n" and os.path.exists(os.path.join(tmp, "me", "profile.md")), "set-up")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_folder_with_a_subfolder_gets_the_job_search_subfolder():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        write_file(tmp, "cv.pdf", "x")
        os.makedirs(os.path.join(tmp, "Old"))
        before = snapshot(tmp)
        code, out, _ = install(tmp)
        ok(code == 0 and "USE_SUBFOLDER" in out and snapshot(tmp).items() >= before.items(), (code, out))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_remembers_the_job_search_subfolder():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        old = make_source(tmp, "old", "0.2.9")
        new = make_source(tmp, "new", "0.3.9", files={"kit/playbook/cv.md": "NEW PLAYBOOK\n"})
        parent = os.path.join(tmp, "parent")
        write_file(parent, "notes/todo.txt", "x\n")
        sub = os.path.join(parent, "job-search")
        code, out, err = install(sub, script=os.path.join(old, "kit", "scripts", "install.py"))
        ok(code == 0 and out.startswith("set up:"), (code, out, err))
        write_file(sub, "me/profile.md", "mine\n")
        code, out, err = install(parent, script=os.path.join(old, "kit", "scripts", "install.py"))
        ok(code == 0 and out.splitlines()[-1].startswith("USE_SUBFOLDER: job-search"), (code, out, err))
        code, out, err = install(parent, script=os.path.join(new, "kit", "scripts", "install.py"))
        ok(code == 0 and "updated: 0.2.9 -> 0.3.9" in out and out.splitlines()[-1].startswith("USE_SUBFOLDER: job-search"), (code, out, err))
        ok(read_file(sub, "kit/playbook/cv.md") == "NEW PLAYBOOK\n" and read_file(sub, "kit/VERSION").strip() == "0.3.9", "subfolder not refreshed")
        ok(read_file(sub, "me/profile.md") == "mine\n" and not os.path.exists(os.path.join(parent, "kit")) and "job-search/CLAUDE.md" in read_file(parent, "CLAUDE.md"), "wrong folder touched")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_never_downgrades():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        old = make_source(tmp, "old", "0.2.9")
        new = make_source(tmp, "new", "0.10.0")
        target = os.path.join(tmp, "work")
        install(target, script=os.path.join(new, "kit", "scripts", "install.py"))
        before = snapshot(target)
        code, out, _ = install(target, script=os.path.join(old, "kit", "scripts", "install.py"))
        ok(code == 0 and out == "ok: folder kit is newer (0.10.0 > 0.2.9)", (code, out))
        ok(snapshot(target) == before, "a downgrade changed files")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_nested_git_leaves_the_parent_repository_alone():
    if not shutil.which("git"):
        raise Skip("needs git")
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        iso = dict(os.environ, HOME=tmp, USERPROFILE=tmp, GIT_CONFIG_GLOBAL=os.path.join(tmp, "nogitconfig"), GIT_CONFIG_NOSYSTEM="1")
        parent = os.path.join(tmp, "parent")
        os.makedirs(parent)
        subprocess.run(["git", "init", "-q"], cwd=parent, env=iso, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        cfg = os.path.join(parent, ".git", "config")
        with open(cfg, "rb") as fh:
            before = fh.read()
        target = os.path.join(parent, "job-search")
        code, out, err = install(target, extra_env=iso)
        ok(code == 0 and out.startswith("set up:"), (code, out, err))
        with open(cfg, "rb") as fh:
            ok(fh.read() == before, "the parent repository config changed")
        ok(os.path.isdir(os.path.join(target, ".git")), "the target has no .git of its own")
        # an existing repository of the person's is left alone, identity included
        own = os.path.join(tmp, "own")
        os.makedirs(own)
        subprocess.run(["git", "init", "-q"], cwd=own, env=iso, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        with open(os.path.join(own, ".git", "config"), "rb") as fh:
            own_before = fh.read()
        code, out, err = install(own, extra_env=iso)
        ok(code == 0 and out.startswith("set up:"), (code, out, err))
        with open(os.path.join(own, ".git", "config"), "rb") as fh:
            ok(fh.read() == own_before, "an existing repository config changed")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_handles_spaces_and_non_ascii_in_the_path():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        target = os.path.join(tmp, "Mi búsqueda de trabajo ñ")
        code, out, err = install(target)
        ok(code == 0 and out.startswith("set up:"), (code, out, err))
        ok(os.path.exists(os.path.join(target, "me", "profile.md")), "no profile")
        code, out, _ = install(target)
        ok(out == "ok: up to date (0.4.0)", out)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_refresh_ignores_hostile_manifest_lines():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        new = make_source(tmp, "new", "0.3.9")
        target = os.path.join(tmp, "work")
        install(target, script=os.path.join(new, "kit", "scripts", "install.py"))
        write_file(target, "kit/VERSION", "0.1.0\n")
        write_file(tmp, "victim.txt", "keep\n")
        write_file(target, "me/keep.md", "keep\n")
        write_file(target, "keep-top.txt", "keep\n")
        outside = os.path.join(tmp, "victim.txt").replace(os.sep, "/")
        with open(os.path.join(target, "kit", "MANIFEST"), "a", encoding="utf-8", newline="\n") as fh:
            fh.write("kit/../../victim.txt\n../victim.txt\nexamples/../../victim.txt\n" + outside + "\nme/keep.md\nkeep-top.txt\n")
        code, out, err = install(target, script=os.path.join(new, "kit", "scripts", "install.py"))
        ok(code == 0 and out.startswith("updated:"), (code, out, err))
        ok(read_file(tmp, "victim.txt") == "keep\n" and read_file(target, "me/keep.md") == "keep\n"
           and read_file(target, "keep-top.txt") == "keep\n", "a hostile manifest line deleted a file")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_copies_are_writable_when_the_source_is_read_only():
    if os.name == "nt":
        raise Skip("POSIX permissions")
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        src = make_source(tmp, "src", "0.3.9")
        for rel in ("kit/playbook/cv.md", "kit/update.sh", "CLAUDE.md"):
            os.chmod(os.path.join(src, *rel.split("/")), 0o444 if rel != "kit/update.sh" else 0o555)
        target = os.path.join(tmp, "work")
        script = os.path.join(src, "kit", "scripts", "install.py")
        code, out, err = install(target, script=script)
        ok(code == 0, (code, out, err))
        for rel in ("kit/playbook/cv.md", "kit/update.sh", "CLAUDE.md"):
            ok(os.access(os.path.join(target, *rel.split("/")), os.W_OK), f"{rel} is not writable")
        ok(os.access(os.path.join(target, "kit", "update.sh"), os.X_OK), "update.sh lost its executable bit")
        write_file(src, "kit/VERSION", "0.4.0\n")
        code, out, err = install(target, script=script)
        ok(code == 0 and out.startswith("updated:"), (code, out, err))
        ok(os.access(os.path.join(target, "kit", "playbook", "cv.md"), os.W_OK), "refreshed copy not writable")
    finally:
        for dp, dns, fns in os.walk(tmp):
            for n in dns + fns:
                try:
                    os.chmod(os.path.join(dp, n), 0o755)
                except OSError:
                    pass
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_refresh_writes_the_version_last():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        old = make_source(tmp, "old", "0.2.9")
        new = make_source(tmp, "new", "0.3.9", files={"kit/playbook/cv.md": "NEW PLAYBOOK\n", "kit/playbook/zz.md": "ZZ\n"},
                          manifest_extra=["kit/playbook/zz.md"])
        target = os.path.join(tmp, "work")
        install(target, script=os.path.join(old, "kit", "scripts", "install.py"))
        blocker = os.path.join(target, "kit", "playbook", "zz.md")
        os.makedirs(blocker)  # a folder where a file must go: that copy fails
        code, out, err = install(target, script=os.path.join(new, "kit", "scripts", "install.py"))
        ok(code == 2 and "Traceback" not in err, (code, out, err))
        ok(read_file(target, "kit/VERSION").strip() == "0.2.9", "VERSION moved before the refresh finished")
        os.rmdir(blocker)
        code, out, err = install(target, script=os.path.join(new, "kit", "scripts", "install.py"))
        ok(code == 0 and out == "updated: 0.2.9 -> 0.3.9", (code, out, err))
        ok(read_file(target, "kit/playbook/zz.md") == "ZZ\n" and read_file(target, "kit/playbook/cv.md") == "NEW PLAYBOOK\n", "redo incomplete")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_never_adopts_a_code_project_or_the_home_folder():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        for marker in (".git", "package.json", "pyproject.toml", "Cargo.toml", "go.mod", "pom.xml", "Makefile",
                       "node_modules", ".vscode", ".idea"):
            proj = os.path.join(tmp, "p-" + marker.strip("."))
            write_file(proj, "src/main.txt", "code\n")
            write_file(proj, marker + "/x" if marker in (".git", "node_modules", ".vscode", ".idea") else marker, "x\n")
            before = snapshot(proj)
            for extra in ((), ("--here",)):
                code, out, err = install(proj, *extra)
                ok(code == 3 and out.startswith("NOT_HERE"), (marker, extra, code, out, err))
                ok(snapshot(proj) == before, f"{marker}: the project was changed")
        # an empty folder that is the home folder is refused too
        home = os.path.join(tmp, "home")
        os.makedirs(home)
        env = {"HOME": home, "USERPROFILE": home}
        code, out, _ = install(home, extra_env=env)
        ok(code == 3 and out.startswith("NOT_HERE") and not os.listdir(home), (code, out))
        write_file(home, "Documents/cv.pdf", "x")
        code, out, _ = install(home, "--here", extra_env=env)
        ok(code == 3 and out.startswith("NOT_HERE"), (code, out))
        # the same folder is fine when it is not the home folder
        code, out, _ = install(home, extra_env={"HOME": tmp, "USERPROFILE": tmp})
        ok(code == 0 and "USE_SUBFOLDER" in out, (code, out))
        # a filesystem root is never used (nothing is written there)
        root = os.path.abspath(os.sep)
        code, out, _ = install(root)
        ok(code == 3 and out.startswith("NOT_HERE"), (code, out))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_honours_an_existing_job_search_kit_inside_a_project():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        proj = os.path.join(tmp, "proj")
        write_file(proj, "package.json", "{}\n")
        code, out, err = install(os.path.join(proj, "job-search"))
        ok(code == 0 and out.startswith("set up:"), (code, out, err))
        before = snapshot(proj)
        code, out, err = install(proj)
        ok(code == 0 and out.splitlines()[-1].startswith("USE_SUBFOLDER: job-search"), (code, out, err))
        ok(snapshot(proj) == before and not os.path.exists(os.path.join(proj, "CLAUDE.md")), "the project got a pointer or changed")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_here_after_a_pointer_replaces_the_pointer():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        write_file(tmp, "notes/todo.txt", "buy milk\n")
        code, out, _ = install(tmp)
        ok(code == 0 and "USE_SUBFOLDER" in out, (code, out))
        note = read_file(tmp, "CLAUDE.md")
        ok("any other task" in note and "job-search/CLAUDE.md" in note, note)
        code, out, err = install(tmp, "--here")
        ok(code == 0 and out.startswith("set up:"), (code, out, err))
        ok(read_file(tmp, "CLAUDE.md") != note and "job-search/CLAUDE.md" not in read_file(tmp, "CLAUDE.md"), "pointer stayed")
        ok(read_file(tmp, "notes/todo.txt") == "buy milk\n", "their file was touched")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_never_writes_a_pointer_over_their_own_claude_md():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        write_file(tmp, "CLAUDE.md", "their rules\n")
        write_file(tmp, "notes/todo.txt", "buy milk\n")
        code, out, _ = install(tmp)
        ok(code == 0 and "USE_SUBFOLDER" in out and read_file(tmp, "CLAUDE.md") == "their rules\n", (code, out))
        ok(os.path.exists(os.path.join(tmp, "job-search", "CLAUDE.md")), "kit not set up in the subfolder")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_found_documents_are_only_things_that_could_be_a_cv():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        write_file(tmp, "notes.txt", "n\n")
        write_file(tmp, "photo.jpg", "x")
        write_file(tmp, "Lebenslauf.TXT", "x")
        write_file(tmp, "old.docx", "x")
        code, out, _ = install(tmp)
        ok("found documents: Lebenslauf.TXT, old.docx" in out and "notes.txt" not in out and "photo.jpg" not in out, out)
        photos = os.path.join(tmp, "photos")
        write_file(photos, "a.jpg", "x")
        write_file(photos, "b.png", "x")
        code, out, _ = install(photos)
        ok(code == 0 and "USE_SUBFOLDER" in out and "found documents" not in out, (code, out))
        ok(not os.path.exists(os.path.join(photos, "me")), "a folder with photos was filled")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def templates_are_tiny_and_carry_no_comments():
    for rel in ("me/profile.md", "me/facts.md", "me/voice.md", "me/lessons.md", "jobs/STATUS.md"):
        text = read_file(ROOT, rel)
        ok("<!--" not in text and "example" not in text.lower(), f"{rel}: comment or example left in the template")
    ok(len(read_file(ROOT, "jobs/STATUS.md").split()) <= 3, "the STATUS template must be tiny")
    ok("Last updated" not in read_file(ROOT, "jobs/STATUS.md"), "no Last updated in the template")


@test
def no_python_route_is_wired_in():
    ok(os.path.exists(os.path.join(ROOT, "kit", "playbook", "no-python.md")), "no-python.md missing")
    page = read_file(ROOT, "kit/playbook/no-python.md")
    for want in ("Ctrl+P", "Cmd+P", "winget install -e --id Python.Python.3.12", "offered: install Python", "@page", "<!DOCTYPE html>"):
        ok(want in page, f"no-python.md lacks {want}")
    ok("<script" not in page and "http" not in page.split("```html")[1].split("```")[0], "the skeleton must have no scripts or external files")
    for rel in ("CLAUDE.md", ".claude/skills/setup/SKILL.md", ".claude/skills/cv/SKILL.md"):
        ok("no-python.md" in read_file(ROOT, rel), f"{rel} does not point to no-python.md")
    ok("opened: yes" in read_file(ROOT, "CLAUDE.md"), "CLAUDE.md must say when to claim the CV was opened")


@test
def setup_description_keeps_its_triggers():
    text = read_file(ROOT, ".claude/skills/setup/SKILL.md")
    desc = [ln for ln in text.splitlines() if ln.startswith("description:")][0]
    for want in ("help me find a job", "set me up", "configúrame", "on commence", "richte mich ein", "bare greeting", "empty or not-yet-set-up folder", "looking for work", "how this works"):
        ok(want in desc, f"setup description lost the trigger: {want}")


@test
def facts_stop_words_cover_all_cv_languages():
    for lang in ("en", "es", "fr", "de", "it", "pt", "nl"):
        ok(lang in facts.STOP_WORDS, f"no stop words for {lang}")
    for w in ("il", "della", "uma", "não", "het", "een"):
        ok(facts.fold(w) in facts.STOP, f"{w} should be a stop word")


# ---------- letter.py ----------

LETTER = "Lisboa, 10 de dezembro\n\nOlá, equipa Atlântida,\n\nEscrevo porque o vosso cais em Sétubal procura quem saiba de logística e eu passei seis anos a organizar cargas.\n\nCom os melhores cumprimentos,\nTest Person\n"


def letter_run(w, text, *args):
    path = w.write(os.path.join(w.tmp, "jobs", "postings", "acme-letter.txt"), text)
    return run("letter.py", path, "--base", w.base, *args)


@test
def letter_builds_a_one_page_pdf_with_accents():
    w = Work(base_cv())
    try:
        rc, out, err = letter_run(w, LETTER, "--out", "Test_Person_Carta_Acme", "--open")
        ok(rc == 0 and "pages: 1" in out and out.strip().splitlines()[-1] == "opened: no", (rc, out, err))
        pdf = os.path.join(w.pdf_dir, "Test_Person_Carta_Acme.pdf")
        ok(os.path.exists(pdf), "no pdf")
        text = words(check.pdf_text(pdf))
        for want in ("Test Person", "test@example.com", "Olá, equipa Atlântida", "Sétubal", "Com os melhores cumprimentos, Test Person"):
            ok(want in text, f"{want!r} not in the letter: {text}")
        ok(w.pages and len(__import__("pypdf").PdfReader(pdf).pages) == 1, "not one page")
        ok(not any(f.endswith(".txt") for f in os.listdir(w.pdf_dir)), "the pdf folder must hold only PDFs")
        rc, out, err = letter_run(w, LETTER)
        ok(rc == 0 and os.path.exists(os.path.join(w.pdf_dir, "acme-letter.pdf")) and "opened:" not in out, "default name is the text file's")
    finally:
        w.done()


@test
def letter_uses_the_dejavu_fallback_for_other_alphabets():
    w = Work(base_cv(name="Zofia Łukasiewicz"))
    try:
        rc, out, err = letter_run(w, "Szanowni Państwo,\n\nPiszę w sprawie stanowiska w Łodzi.\n\nZ poważaniem\n", "--out", "L")
        ok(rc == 0, (rc, out, err))
        pdf = os.path.join(w.pdf_dir, "L.pdf")
        text = words(check.pdf_text(pdf))
        ok("Łukasiewicz" in text and "Łodzi" in text and "poważaniem" in text, text)
        rc, out, err = letter_run(w, "Hello\n\n\u4f60\u597d\n", "--out", "L2")
        ok("cannot be shown" in err, err)
    finally:
        w.done()


@test
def letter_too_long_is_a_clear_error_and_writes_nothing():
    w = Work(base_cv())
    try:
        long_text = "\n\n".join(["This paragraph says something about the work and goes on for a while. " * 4] * 14)
        rc, out, err = letter_run(w, long_text, "--out", "Long")
        ok(rc != 0 and "does not fit on one page" in err and "Traceback" not in err, (rc, err))
        ok(not os.path.exists(os.path.join(w.pdf_dir, "Long.pdf")), "a pdf was written")
        rc, out, err = run("letter.py", os.path.join(w.tmp, "missing.txt"), "--base", w.base)
        ok(rc != 0 and "not found" in err.lower(), err)
    finally:
        w.done()


@test
def letter_out_name_and_overwrite_rules():
    w = Work(base_cv())
    try:
        for bad in ("", ".hidden", ".pdf"):
            rc, out, err = letter_run(w, LETTER, "--out", bad)
            ok(rc == 1 and "--out" in err and "Traceback" not in err, (bad, rc, err))
        existing = os.path.join(w.pdf_dir, "Test_Person_CV.pdf")
        os.makedirs(w.pdf_dir, exist_ok=True)
        with open(existing, "wb") as f:
            f.write(b"%PDF cv")
        rc, out, err = letter_run(w, LETTER, "--out", "Test_Person_CV")
        ok(rc == 1 and "already exists" in err, (rc, err))
        with open(existing, "rb") as f:
            ok(f.read() == b"%PDF cv", "the CV was overwritten")
        rc, out, err = letter_run(w, LETTER, "--out", "Test_Person_CV", "--force")
        ok(rc == 0, err)
        # the letter word must be a whole _-separated segment: "Cartagena" is not "carta"
        city = os.path.join(w.pdf_dir, "Maria_Cartagena_CV.pdf")
        with open(city, "wb") as f:
            f.write(b"%PDF cv")
        rc, out, err = letter_run(w, LETTER, "--out", "Maria_Cartagena_CV")
        ok(rc == 1 and "already exists" in err, (rc, err))
        with open(city, "rb") as f:
            ok(f.read() == b"%PDF cv", "a CV with a city in its name was overwritten")
        for _ in range(2):
            rc, out, err = letter_run(w, LETTER, "--out", "maria_CARTA_Acme")
            ok(rc == 0, err)
        for word in ("Anschreiben", "Lettre"):
            for _ in range(2):  # the second run replaces the first letter
                rc, out, err = letter_run(w, LETTER, "--out", f"Test_Person_{word}_Acme")
                ok(rc == 0, (word, err))
    finally:
        w.done()


@test
def letter_keeps_short_lines_and_bold_subject():
    w = Work(base_cv())
    try:
        text = ("Acme GmbH\nFrau Muster\nBerlin\n\nBerlin, 10. Dezember 2026\n\n**Bewerbung als Logistiker**\n\n"
                "Sehr geehrte Frau Muster,\n\nich bewerbe mich.\n\nMit freundlichen Gr\u00fc\u00dfen\nTest Person\n")
        rc, out, err = letter_run(w, text, "--out", "Test_Person_Anschreiben_Acme")
        ok(rc == 0, err)
        lines = [ln.strip() for ln in check.pdf_text(os.path.join(w.pdf_dir, "Test_Person_Anschreiben_Acme.pdf")).splitlines()]
        ok("Frau Muster" in lines and "Berlin" in lines and "Test Person" in lines, lines)
        ok("Bewerbung als Logistiker" in lines and not any("**" in ln for ln in lines), lines)
    finally:
        w.done()


@test
def where_line_shows_the_folders_to_click_through():
    w = Work(base_cv())
    try:
        # plain case: run in the folder that was opened
        rc, out, err = run("cv.py", "--base", w.base, "--open", cwd=w.tmp)
        lines = out.strip().splitlines()
        ok(lines[-2] == "where: jobs > cv > pdf > Test_Person_CV.pdf" and lines[-1] == "opened: no", out)
        rc, out, err = letter_run(w, LETTER, "--out", "Test_Person_Carta_Acme")
        ok("where: jobs > cv > pdf > Test_Person_Carta_Acme.pdf" in out, out)
        # the work is in job-search and the parent holds the kit's pointer
        parent = tempfile.mkdtemp(prefix="lb-where-")
        try:
            sub = os.path.join(parent, "job-search")
            shutil.copytree(w.tmp, sub)
            rc, out, err = run("cv.py", "--base", os.path.join(sub, "me", "cv.json"), cwd=sub)
            ok("where: job-search > jobs > cv > pdf > Test_Person_CV.pdf" in out, out)  # no pointer: still names job-search
            # run from me/ or kit/ inside it: still counted from the folder that holds jobs/
            os.makedirs(os.path.join(sub, "kit"), exist_ok=True)
            for inner in ("me", "kit"):
                rc, out, err = run("cv.py", "--base", os.path.join(sub, "me", "cv.json"), cwd=os.path.join(sub, inner))
                ok("where: job-search > jobs > cv > pdf > Test_Person_CV.pdf" in out, (inner, out))
            with open(os.path.join(parent, "CLAUDE.md"), "w", encoding="utf-8") as f:
                f.write("# Job search (lucky-break)\n\nThe folder `job-search` here holds a job search.\n")
            rc, out, err = run("cv.py", "--base", os.path.join(sub, "me", "cv.json"), cwd=sub)
            ok("where: job-search > jobs > cv > pdf > Test_Person_CV.pdf" in out, out)
            letter = os.path.join(sub, "jobs", "postings", "acme-letter.txt")
            os.makedirs(os.path.dirname(letter), exist_ok=True)
            with open(letter, "w", encoding="utf-8") as f:
                f.write(LETTER)
            rc, out, err = run("letter.py", letter, "--base", os.path.join(sub, "me", "cv.json"),
                               "--out", "Test_Person_Carta_Acme", cwd=sub)
            ok("where: job-search > jobs > cv > pdf > Test_Person_Carta_Acme.pdf" in out, out)
        finally:
            shutil.rmtree(parent, ignore_errors=True)
    finally:
        w.done()


@test
def cv_notes_a_profile_that_still_says_not_started():
    w = Work(base_cv())
    try:
        profile = os.path.join(w.tmp, "me", "profile.md")
        rc, out, err = w.build()
        ok(rc == 0 and "note:" not in out, out)  # no profile file: no note
        w.write(profile, "# Profile\n\nsetup: not started\n")
        rc, out, err = w.build()
        ok(rc == 0 and 'note: me/profile.md still says "setup: not started": update it now' in out, out)
        w.write(profile, "# Profile\n\nsetup: in progress (next: 3)\n")
        rc, out, err = w.build()
        ok(rc == 0 and "note:" not in out, out)
        core = ["Name on CV", "Location for CV and public pages", "Spoken languages and levels",
                "Allowed to work in (countries or regions)", "Target roles (titles), in priority order",
                "Pay floor and target (currency)"]
        optional = ["Headline (one line)", "Email", "Phone (forms only)", "Links", "Time zone", "Must-haves",
                    "Deal-breakers", "Work setup", "Urgency"]
        full = "# Profile\n\nsetup: done\n\n" + "".join("- %s: x\n" % c for c in core) + \
               "".join("- %s:\n" % o for o in optional)
        w.write(profile, full)
        rc, out, err = w.build()
        ok(rc == 0 and "note:" not in out, out)  # finished, optional lines empty: no note
        w.write(profile, full.replace("- Name on CV: x", "- Name on CV:").replace("- Target roles (titles), in priority order: x", "- Target roles (titles), in priority order:"))
        rc, out, err = w.build()
        ok(rc == 0 and "note:" in out and "Name on CV, Target roles" in out and "Email" not in out, out)
    finally:
        w.done()


@test
def check_warns_about_capitalised_months_per_language():
    cases = {"es": ("Marzo 2021 a la actualidad", "marzo 2021 a la actualidad"),
             "fr": ("Mars 2021 \u00e0 aujourd'hui", "mars 2021 \u00e0 aujourd'hui"),
             "it": ("Giugno-settembre 2016", "giugno-settembre 2016"),
             "pt": ("Mar\u00e7o de 2021 - atual", "mar\u00e7o de 2021 - atual"),
             "nl": ("Maart 2021 - heden", "maart 2021 - heden")}
    for lang, (bad, good) in cases.items():
        for when, flagged in ((bad, True), (good, False)):
            body = {"experience": {"order": ["a"], "items": {"a": {"title": "Role, Firm", "when": when,
                                                                  "bullets": ["Did the work."]}}}}
            # the start of a sentence in body text is never flagged
            w = built(base_cv(lang=lang, summary="Marzo, Mars, Giugno, Maart: una frase.", **body))
            try:
                rc, out, err = w.check()
                warned = "Warning: months are lower case" in out
                ok(warned == flagged and rc == 0, (lang, when, rc, out))
            finally:
                w.done()


@test
def facts_example_and_no_python_details_are_in_the_instructions():
    ok("- when:" in read_file(ROOT, "CLAUDE.md") and "## short-id" in read_file(ROOT, "CLAUDE.md"), "fact format in CLAUDE.md")
    page = read_file(ROOT, "kit/playbook/no-python.md")
    for want in ('cmd /c start ""', "--accept-package-agreements", "--accept-source-agreements", "margin: 0", "same folder"):
        ok(want in page, f"no-python.md lacks {want}")
    ok("python.org" not in page, "no-python.md must not send the person to python.org")


@test
def tracker_update_takes_the_day_it_was_sent():
    tmp = tempfile.mkdtemp(prefix="lb-trk-")
    try:
        run("tracker.py", "add", "--dir", tmp, "--company", "Acme", "--role", "Dev")
        rc, out, err = run("tracker.py", "update", "--dir", tmp, "--company", "Acme", "--applied", "2027-01-03")
        ok(rc == 0, (out, err))
        with open(os.path.join(tmp, "applications.csv"), encoding="utf-8") as f:
            ok("2027-01-03" in f.read(), "date_applied not updated")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def kit_version_matches_the_plugin():
    with open(os.path.join(ROOT, ".claude-plugin", "plugin.json"), encoding="utf-8") as fh:
        plugin = json.load(fh)["version"]
    ok(read_file(ROOT, "kit/VERSION") == plugin + "\n", "kit/VERSION must equal the version in .claude-plugin/plugin.json")
    with open(MANIFEST, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    ok("kit/VERSION" in lines and "kit/scripts/install.py" in lines, "kit/VERSION and install.py must be in kit/MANIFEST")
    for rel in ("lucky-break.zip", "lucky-break-brief.md", "Maya_Ortiz_CV_Tidewater.pdf"):
        ok(rel not in lines, f"{rel} must never be in kit/MANIFEST")
    ok("## " + plugin + " (" in read_file(ROOT, "CHANGELOG.md"), "CHANGELOG.md has no section for this version")


@test
def skills_share_the_folder_first_paragraph():
    found = set()
    for name in ("setup", "apply", "cv", "scout", "prep"):
        text = read_file(ROOT, f".claude/skills/{name}/SKILL.md")
        ok(text.count("**Folder first.**") == 1, f"{name}: needs exactly one Folder first paragraph")
        para = text[text.index("**Folder first.**"):].split("\n\n")[0]
        ok('${CLAUDE_SKILL_DIR}/../../../kit/scripts/install.py' in para, f"{name}: install.py command")
        ok("lucky-break repository" not in text and "Use this template" not in text, f"{name}: old wording left")
        ok("`CLAUDE.md` in the person's job-search folder" in text, f"{name}: core rules wording")
        found.add(para)
    ok(len(found) == 1, "the Folder first paragraph differs between skills")
    ok(len(next(iter(found)).split()) <= 200, "Folder first is too long")


@test
def instructions_stay_short_and_consistent():
    ok(len(read_file(ROOT, "CLAUDE.md").split()) < 2000, "CLAUDE.md must stay under 2000 words")
    lines = set()
    for name in ("setup", "apply", "cv", "scout", "prep"):
        text = read_file(ROOT, f".claude/skills/{name}/SKILL.md")
        desc = [ln for ln in text.splitlines() if ln.startswith("description:")][0]
        ok(len(desc.split()) <= 70, f"{name}: description too long")
        ok("3 to 5 questions" not in text, f"{name}: old question count")
        lines.add(tuple(ln for ln in text.splitlines() if ln.startswith(("**Core rules**", "**To the person**"))))
    ok(len(lines) == 1, "Core rules and To the person lines differ between skills")
    setup = read_file(ROOT, ".claude/skills/setup/SKILL.md")
    ok(setup.index("**First reply.**") < setup.index("**Folder first.**"), "the first-reply rule must come first")


@test
def update_sh_stops_in_a_plugin_copy():
    if not shutil.which("sh") or os.name == "nt":
        raise Skip("needs sh")
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        install(tmp)
        before = snapshot(tmp)
        p = subprocess.run(["sh", os.path.join(tmp, "kit", "update.sh")], cwd=tmp, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        out = p.stdout.decode()
        ok(p.returncode == 0 and "plugin" in out and len(out.strip().splitlines()) == 1, (p.returncode, out))
        ok(snapshot(tmp) == before, "update.sh changed a plugin copy")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def scripts_run_in_a_set_up_folder():
    tmp = tempfile.mkdtemp(prefix="lb-inst-")
    try:
        install(tmp)
        e = dict(os.environ, PYTHONIOENCODING="utf-8")
        for args in (["kit/scripts/tracker.py", "due"], ["kit/scripts/facts.py", "--lint"],
                     ["kit/scripts/tracker.py", "prospect", "list"]):
            p = subprocess.run([sys.executable] + args, cwd=tmp, env=e, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            ok(p.returncode == 0, f"{' '.join(args)}: {p.stdout.decode()[-300:]} {p.stderr.decode()[-300:]}")
        p = subprocess.run([sys.executable, "kit/scripts/cv.py"], cwd=tmp, env=e, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        ok(b"Traceback" not in p.stderr, "cv.py crashed in a set-up folder")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def no_kit_file_is_over_256_kib():
    big = []
    for rel in read_file(ROOT, "kit/MANIFEST").splitlines():
        rel = rel.strip()
        path = os.path.join(ROOT, rel)
        if rel and not rel.startswith("#") and os.path.isfile(path) and os.path.getsize(path) > 256 * 1024:
            big.append(rel)
    ok(not big, f"over 256 KiB: {big}")


@test
def install_script_has_no_dashes():
    with open(INSTALL, encoding="utf-8") as fh:
        text = fh.read()
    ok("\u2014" not in text and "\u2013" not in text, "install.py has an em or en dash")


# ---------- the ready-made folder (job-search.zip) ----------

BUNDLE = os.path.join(SCRIPTS, "bundle.py")


def build_bundle(tmp, name="job-search.zip"):
    out = os.path.join(tmp, name)
    p = subprocess.run([sys.executable, BUNDLE, out], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    ok(p.returncode == 0, p.stdout.decode() + p.stderr.decode())
    return out


@test
def bundle_has_what_a_ready_made_folder_needs_and_nothing_else():
    import zipfile
    tmp = tempfile.mkdtemp(prefix="lb-bun-")
    try:
        with zipfile.ZipFile(build_bundle(tmp)) as z:
            names = z.namelist()
            ok(names == sorted(names), "entries must be sorted")
            for rel in ("CLAUDE.md", "AGENTS.md", "READ ME.txt", ".gitignore", "kit/VERSION", "kit/MANIFEST", "me/profile.md",
                        "jobs/STATUS.md", "kit/scripts/cv.py", "kit/scripts/install.py", "requirements.txt"):
                ok(rel in names, f"{rel} missing")
            for s in ("setup", "apply", "cv", "scout", "prep"):
                ok(f".claude/skills/{s}/SKILL.md" in names, f"skill {s} missing")
            for rel in names:
                ok(not rel.startswith((".git/", "examples/", ".claude-plugin", "hooks/", "docs/", ".github"))
                   and not (rel.startswith("README") or "/" in rel and rel.split("/")[-1].startswith("README"))
                   and rel != "kit/scripts/bundle.py" and "__pycache__" not in rel, f"{rel} must not be in the bundle")
            ok(len({n.split("/")[0] for n in names if "/" in n} & {"job-search"}) == 0 and "job-search/" not in names, "no wrapper folder")
            ok(all(i.file_size <= 256 * 1024 for i in z.infolist()), "an entry is over 256 KiB")
            ok(all(i.date_time == (2020, 1, 1, 0, 0, 0) for i in z.infolist()), "timestamps must be fixed")
            text = z.read("READ ME.txt").decode("utf-8")
            ok(text.startswith("To start: open this folder in the Claude app (the Code tab) and say hello. Nothing else needs to be installed.\n"), text)
            lines = [ln for ln in text.splitlines() if ln.strip()]
            ok(4 <= len(lines) <= 6 and "\u2014" not in text and "\u2013" not in text, text)
            ok(not any(n.startswith("kit/tests/") for n in names), "kit/tests must not be in the bundle")
            ok("kit/tests/" not in z.read("kit/MANIFEST").decode("utf-8"), "the bundle manifest lists kit/tests")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def copy_source_tree(dst):
    """A copy of the repository's working files (no .git, no dist, no examples) to build a bundle from."""
    skip = {".git", "dist", "__pycache__", "examples"}
    for dirpath, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in skip]
        for f in files:
            if f.endswith(".zip"):
                continue
            src = os.path.join(dirpath, f)
            out = os.path.join(dst, os.path.relpath(src, ROOT))
            os.makedirs(os.path.dirname(out), exist_ok=True)
            shutil.copy2(src, out)


STRAYS = ("me/source/MyReal.pdf", "jobs/postings/acme.md", ".claude/skills/cv/notes.bak")


def run_bundle_in(tree, out):
    p = subprocess.run([sys.executable, os.path.join(tree, "kit", "scripts", "bundle.py"), out],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.returncode, p.stdout.decode() + p.stderr.decode()


@test
def bundle_refuses_stray_files_without_git():
    tmp = tempfile.mkdtemp(prefix="lb-bun-")
    try:
        tree = os.path.join(tmp, "tree")
        copy_source_tree(tree)
        code, msg = run_bundle_in(tree, os.path.join(tmp, "ok.zip"))
        ok(code == 0, msg)  # a plain copy is not a checkout: the fixed list applies and passes
        for rel in STRAYS:
            write_file(tree, rel, "private\n")
            out = os.path.join(tmp, "x.zip")
            code, msg = run_bundle_in(tree, out)
            ok(code == 2 and rel in msg and not os.path.exists(out), (rel, code, msg))
            os.remove(os.path.join(tree, *rel.split("/")))
        code, msg = run_bundle_in(tree, os.path.join(tmp, "ok2.zip"))
        ok(code == 0, msg)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def bundle_refuses_stray_files_in_a_checkout():
    if not shutil.which("git"):
        raise Skip("needs git")
    tmp = tempfile.mkdtemp(prefix="lb-bun-")
    try:
        tree = os.path.join(tmp, "tree")
        copy_source_tree(tree)
        if subprocess.run(["git", "init", "-q"], cwd=tree).returncode != 0:
            raise Skip("git init failed")
        subprocess.run(["git", "add", "-A"], cwd=tree, check=True)
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@localhost", "-c", "commit.gpgsign=false", "commit", "-qm", "t"],
                       cwd=tree, check=True, stdout=subprocess.PIPE)
        code, msg = run_bundle_in(tree, os.path.join(tmp, "ok.zip"))
        ok(code == 0, msg)
        for rel in STRAYS:
            write_file(tree, rel, "private\n")
            out = os.path.join(tmp, "x.zip")
            code, msg = run_bundle_in(tree, out)
            ok(code == 2 and rel in msg and not os.path.exists(out), (rel, code, msg))
            # even once it is ignored by git, it must not ship silently
            write_file(tree, ".git/info/exclude", rel + "\n")
            code, msg = run_bundle_in(tree, out)
            ok(code == 2 and rel in msg, (rel, code, msg))
            write_file(tree, ".git/info/exclude", "\n")
            os.remove(os.path.join(tree, *rel.split("/")))
        # an edited template file under me/ is refused too
        write_file(tree, "me/voice.md", "my own voice\n")
        code, msg = run_bundle_in(tree, os.path.join(tmp, "x.zip"))
        ok(code == 2 and "me/voice.md" in msg, (code, msg))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def bundle_template_list_matches_the_repository():
    if not shutil.which("git"):
        raise Skip("needs git")
    p = subprocess.run(["git", "-C", ROOT, "ls-files", ".claude/skills", "me", "jobs"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode != 0:
        raise Skip("not a git checkout")
    sys.path.insert(0, SCRIPTS)
    import bundle
    ok(sorted(bundle.TEMPLATE_FILES) == sorted(p.stdout.decode().split()), "TEMPLATE_FILES in bundle.py is out of date")


@test
def bundle_builds_byte_identical_twice():
    tmp = tempfile.mkdtemp(prefix="lb-bun-")
    try:
        a, b = build_bundle(tmp, "a.zip"), build_bundle(tmp, "b.zip")
        with open(a, "rb") as fa, open(b, "rb") as fb:
            ok(fa.read() == fb.read(), "two builds differ")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def bundle_unpacked_is_left_alone_by_install_and_install_skips_bundle_py():
    import zipfile
    tmp = tempfile.mkdtemp(prefix="lb-bun-")
    try:
        z = build_bundle(tmp)
        folder = os.path.join(tmp, "job-search")
        with zipfile.ZipFile(z) as zf:
            zf.extractall(folder)
        before = snapshot(folder)
        code, out, err = install(folder, script=os.path.join(folder, "kit", "scripts", "install.py"))
        ok(code == 0 and out.startswith("ok:") and "\n" not in out, (code, out, err))
        ok(snapshot(folder) == before and not os.path.exists(os.path.join(folder, ".git")), "the unpacked bundle was changed")
        ok("kit/scripts/bundle.py" in read_file(ROOT, "kit/MANIFEST"), "update.sh lists the builder")
        fresh = os.path.join(tmp, "fresh")
        os.makedirs(fresh)
        install(fresh)
        ok(not os.path.exists(os.path.join(fresh, "kit", "scripts", "bundle.py")), "install copied bundle.py")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_update_refreshes_a_ready_made_folder_and_keeps_the_persons_files():
    import zipfile
    tmp = tempfile.mkdtemp(prefix="lb-bun-")
    try:
        folder = os.path.join(tmp, "job-search")
        with zipfile.ZipFile(build_bundle(tmp)) as zf:
            zf.extractall(folder)
        write_file(folder, "me/profile.md", "mine\n")
        write_file(folder, "kit/VERSION", "0.0.1\n")
        write_file(folder, ".claude/skills/setup/SKILL.md", "old\n")
        write_file(folder, "READ ME.txt", "keep\n")
        write_file(folder, "jobs/STATUS.md", "mine too\n")
        # the new kit is another unpacked bundle: run its install.py against the old folder
        new = os.path.join(tmp, "new")
        with zipfile.ZipFile(os.path.join(tmp, "job-search.zip")) as zf:
            zf.extractall(new)
        code, out, err = install(folder, "--update", script=os.path.join(new, "kit", "scripts", "install.py"))
        ok(code == 0 and out.startswith("updated: 0.0.1 -> 0.4.0"), (code, out, err))
        ok(read_file(folder, "me/profile.md") == "mine\n" and read_file(folder, "jobs/STATUS.md") == "mine too\n", "personal files changed")
        ok(read_file(folder, ".claude/skills/setup/SKILL.md") == read_file(new, ".claude/skills/setup/SKILL.md"), "skills not refreshed")
        ok(read_file(folder, "READ ME.txt") == "keep\n" and read_file(folder, "kit/VERSION").strip() == "0.4.0", "read me or version")
        code, out, _ = install(folder, "--update", script=os.path.join(new, "kit", "scripts", "install.py"))
        ok(code == 0 and out.startswith("ok: nothing to update"), out)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_update_removes_dropped_skill_files_and_keeps_the_persons_own_skills():
    import zipfile
    tmp = tempfile.mkdtemp(prefix="lb-bun-")
    try:
        folder = os.path.join(tmp, "job-search")
        with zipfile.ZipFile(build_bundle(tmp)) as zf:
            zf.extractall(folder)
        new = os.path.join(tmp, "new")
        with zipfile.ZipFile(os.path.join(tmp, "job-search.zip")) as zf:
            zf.extractall(new)
        # the OLD kit shipped two more skill files, one of them a whole skill
        old = read_file(folder, "kit/MANIFEST").splitlines() + [".claude/skills/cv/old-note.md", ".claude/skills/gone/SKILL.md"]
        write_file(folder, "kit/MANIFEST", "\n".join(sorted(old)) + "\n")
        write_file(folder, ".claude/skills/cv/old-note.md", "dropped\n")
        write_file(folder, ".claude/skills/gone/SKILL.md", "dropped\n")
        # the person's own: an extra file in a shipped skill folder, and a skill of their own
        write_file(folder, ".claude/skills/cv/my-notes.md", "mine\n")
        write_file(folder, ".claude/skills/mine/SKILL.md", "mine\n")
        write_file(folder, ".claude/skills/mine/extra.md", "mine\n")
        write_file(folder, "me/profile.md", "mine\n")
        write_file(folder, "kit/VERSION", "0.0.1\n")
        code, out, err = install(folder, "--update", script=os.path.join(new, "kit", "scripts", "install.py"))
        ok(code == 0 and out.startswith("updated:"), (code, out, err))
        ok(not os.path.exists(os.path.join(folder, ".claude", "skills", "cv", "old-note.md")), "dropped skill file stayed")
        ok(not os.path.exists(os.path.join(folder, ".claude", "skills", "gone")), "dropped skill folder stayed")
        for rel in (".claude/skills/cv/my-notes.md", ".claude/skills/mine/SKILL.md", ".claude/skills/mine/extra.md", "me/profile.md"):
            ok(read_file(folder, rel) == "mine\n", f"{rel} was touched")
        ok(os.path.isfile(os.path.join(folder, ".claude", "skills", "cv", "SKILL.md")), "a current skill vanished")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def install_update_never_downgrades_and_needs_an_existing_folder():
    import zipfile
    tmp = tempfile.mkdtemp(prefix="lb-bun-")
    try:
        folder = os.path.join(tmp, "job-search")
        with zipfile.ZipFile(build_bundle(tmp)) as zf:
            zf.extractall(folder)
        write_file(folder, "kit/VERSION", "9.0.0\n")
        write_file(folder, "me/profile.md", "mine\n")
        script = os.path.join(folder, "kit", "scripts", "install.py")
        new = os.path.join(tmp, "new")
        with zipfile.ZipFile(os.path.join(tmp, "job-search.zip")) as zf:
            zf.extractall(new)
        newscript = os.path.join(new, "kit", "scripts", "install.py")
        code, out, _ = install(folder, "--update", script=newscript)
        ok(code == 0 and out.startswith("ok: nothing to update") and read_file(folder, "kit/VERSION").strip() == "9.0.0", out)
        code, _out, err = install(os.path.join(tmp, "nope"), "--update", script=newscript)
        ok(code == 2 and not os.path.exists(os.path.join(tmp, "nope")), (code, err))
        write_file(new, "kit/VERSION", "\n")
        write_file(folder, "kit/VERSION", "0.0.1\n")
        code, _out, err = install(folder, "--update", script=newscript)
        ok(code == 2 and read_file(folder, "kit/VERSION").strip() == "0.0.1", (code, err))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def updating_playbook_covers_all_three_copies_and_claude_md_points_to_it():
    text = read_file(ROOT, "kit/playbook/updating.md")
    for want in ("releases/latest/download/job-search.zip", "--update", "Invoke-WebRequest", "kit/update.sh", "/plugin update", "Ask before"):
        ok(want in text, f"updating.md lacks {want}")
    ok("kit/playbook/updating.md" in read_file(ROOT, "CLAUDE.md"), "CLAUDE.md must point to updating.md")


@test
def first_message_rule_is_near_the_top_of_claude_md():
    text = read_file(ROOT, "CLAUDE.md")
    i = text.index("setup: not started")
    ok(i < text.index("## Where things live"), "the first-message rule must come before the file table")
    ok("bare greeting" in text[:i + 800] and "jobs/STATUS.md" in text[i:i + 800], "rule wording")
    ok("setup: not started" in read_file(ROOT, "me/profile.md"), "the marker the rule names must be the template's")


@test
def readmes_are_short_and_alike():
    import re
    names = ("README.md", "README.es.md", "README.fr.md", "README.de.md")
    heads, links = set(), set()
    for name in names:
        text = read_file(ROOT, name)
        lines = text.split("\n")
        ok("\u2014" not in text and "\u2013" not in text, f"{name}: em or en dash")
        ok(len(text.split()) <= 350, f"{name}: too long for a one-minute read")
        ok(lines[6].endswith("(Edgar)"), f"{name}: line 7 (the author's note) must stay on line 7")
        heads.add(tuple(ln.split(" ")[0] for ln in lines if ln.startswith("#")))
        ok("releases/latest/download/job-search.zip" in text and "edgarbarrantes.github.io/lucky-break" in text, f"{name}: download or site link")
        for want in ("PRIVACY.md", "LICENSE", ".github/CONTRIBUTING.md", "lucky-break/issues"):
            ok(want in text, f"{name}: lacks a link to {want}")
        ok(len(re.findall(r"^\d\. ", text, re.M)) == 3, f"{name}: the Start section needs three steps")
        for target in re.findall(r"\]\((?!https?:)([^)#]+)\)", text):
            ok(os.path.exists(os.path.join(ROOT, target)), f"{name}: link to missing {target}")
        links.add(len(re.findall(r"\]\(", text)))
    ok(len(heads) == 1, "the four READMEs must have the same number and levels of headings")
    ok(len(links) == 1, "the four READMEs must have the same number of links")
    contributing = read_file(ROOT, ".github/CONTRIBUTING.md")
    for want in ("What the plugin runs on its own", "Do not use **Fork**", "lucky-break.zip", "/plugin install", "kit/update.sh"):
        ok(want in contributing, f"CONTRIBUTING.md lacks {want}")


@test
def site_pages_match():
    import re
    pages = {c: read_file(ROOT, f"docs/{d}index.html") for c, d in (("en", ""), ("es", "es/"), ("fr", "fr/"), ("de", "de/"))}
    ids = {c: re.findall(r'<section id="([^"]+)"', t) for c, t in pages.items()}
    ok(len({tuple(v) for v in ids.values()}) == 1 and ids["en"], f"section ids differ: {ids}")
    ok(os.path.isfile(os.path.join(ROOT, "docs", "style.css")) and os.path.isfile(os.path.join(ROOT, "docs", ".nojekyll")), "style.css or .nojekyll missing")
    for c, t in pages.items():
        ok(f'<html lang="{c}">' in t, f"{c}: lang")
        ok(not re.search(r'(?:src|srcset)=["\']?(?:https?:)?//', t), f"{c}: external src")
        ok(not re.search(r'<link[^>]*rel=["\']stylesheet["\'][^>]*href=["\']?(?:https?:)?//', t), f"{c}: external stylesheet")
        ok("url(http" not in t and "@import" not in t, f"{c}: external url")
        ok(t.count("hreflang=") >= 5, f"{c}: hreflang links")
    for rel in ("docs/style.css",) + tuple(f"docs/{d}index.html" for d in ("", "es/", "fr/", "de/")):
        text = read_file(ROOT, rel)
        ok("\u2014" not in text and "\u2013" not in text, f"{rel}: em or en dash")
        ok(len(text.encode("utf-8")) < 256 * 1024, f"{rel}: too big")


# ---------- runner ----------

def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")
    if sys.argv[1:] == ["--write-manifest"]:
        write_manifest()
        return 0
    only = sys.argv[1:]
    failed = skipped = 0
    chosen = [t for t in TESTS if not only or any(o in t.__name__ for o in only)]
    for fn in chosen:
        try:
            fn()
            print(f"ok    {fn.__name__}")
        except Skip as e:
            skipped += 1
            print(f"skip  {fn.__name__}: {e}")
        except Exception as e:  # noqa: BLE001
            failed += 1
            detail = str(e) if isinstance(e, AssertionError) else traceback.format_exc()
            print(f"FAIL  {fn.__name__}: {detail.strip()[:1500]}")
    print(f"\n{len(chosen) - failed - skipped} passed, {failed} failed, {skipped} skipped")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
