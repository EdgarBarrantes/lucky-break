"""Tests for the kit scripts. Plain Python, no pytest. Run from any folder:

    python3 kit/tests/run.py            # all tests
    python3 kit/tests/run.py font tracker   # only tests whose name contains one of these words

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
    except ImportError:
        sys.exit(f"The Python package {_pkg} is not installed. Run: pip install -r requirements.txt")

import cv  # noqa: E402
import check  # noqa: E402
import facts  # noqa: E402

TESTS = []


def test(fn):
    TESTS.append(fn)
    return fn


class Skip(Exception):
    pass


# ---------- helpers ----------

def run(script, *args, cwd=None, env=None):
    """Run one of the scripts like a user would. Returns (exit code, stdout, stderr)."""
    e = dict(os.environ, PYTHONIOENCODING="utf-8")
    e.update(env or {})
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
        with open(self.stem(name) + ".txt", encoding="utf-8") as f:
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
    """The committed example PDFs and text copies match a fresh build (builds are reproducible)."""
    tmp = tempfile.mkdtemp(prefix="lb-maya-")
    try:
        shutil.copytree(MAYA, os.path.join(tmp, "maya"))
        base = os.path.join(tmp, "maya", "me", "cv.json")
        variant = os.path.join(tmp, "maya", "jobs", "cv", "tidewater.json")
        run("cv.py", "--base", base, variant)
        run("cv.py", "--base", base)
        for name in ("Maya_Ortiz_CV.txt", "Maya_Ortiz_CV_Tidewater.txt", "Maya_Ortiz_CV.pdf", "Maya_Ortiz_CV_Tidewater.pdf"):
            a = os.path.join(MAYA, "jobs", "cv", "pdf", name)
            b = os.path.join(tmp, "maya", "jobs", "cv", "pdf", name)
            with open(a, "rb") as fa, open(b, "rb") as fb:
                ok(fa.read() == fb.read(), f"{name} in examples/maya is stale: run cv.py again and commit it")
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
                    a = os.path.join(src, "jobs", "cv", "pdf", stem + ext)
                    b = os.path.join(tmp, name, "jobs", "cv", "pdf", stem + ext)
                    with open(a, "rb") as fa, open(b, "rb") as fb:
                        ok(fa.read() == fb.read(), f"{stem + ext} in examples/{name} is stale: run cv.py again and commit it")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


@test
def build_is_reproducible():
    w = built(base_cv())
    try:
        with open(w.stem("Test_Person_CV") + ".pdf", "rb") as f:
            first = f.read()
        w.build()
        with open(w.stem("Test_Person_CV") + ".pdf", "rb") as f:
            ok(f.read() == first, "two builds of the same CV differ")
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
    ok(set(cv.LANGS) >= {"en", "es", "fr", "de"}, "en, es, fr, de must exist")


@test
def language_accented_headings_and_earlier_roles():
    c = base_cv(lang="fr")
    c["experience"]["compact"] = ["b"]
    w = built(c)
    try:
        ok("EXPÉRIENCES PROFESSIONNELLES" in w.text(), "accented heading not uppercased correctly")
        ok(cv.LANGS["fr"]["compact"] in w.text() and cv.LANGS["fr"]["compact"] in w.txt(), "earlier roles label missing")
        rc, out, err = w.check()
        ok(rc == 0, out)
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
    rc, out, err = run("cv.py")  # me/cv.json in the repo is the empty template
    if "TODO" in open(os.path.join(ROOT, "me", "cv.json"), encoding="utf-8").read():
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
def check_accepts_guillemets_and_german_quotes():
    w = built(base_cv(summary="«Bonjour» et „Hallo“"))
    try:
        rc, out, err = w.check()
        # German low quote and the closing curly quote are curly quotes: flagged. Guillemets are not.
        w2 = built(base_cv(summary="«Bonjour», un projet"))
        try:
            rc2, out2, err2 = w2.check()
            ok(rc2 == 0, out2)
        finally:
            w2.done()
        ok(rc == 1 and "curly quote" in out, out)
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


# ---------- update.sh ----------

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

    def sh(cwd, *a):
        p = subprocess.run(["sh", os.path.join(cwd, "kit", "update.sh")] + list(a), cwd=cwd, env=env,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        return p.returncode, p.stdout.decode("utf-8", "replace")

    def put(root, rel, text):
        p = os.path.join(root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)

    try:
        up, user = os.path.join(tmp, "up"), os.path.join(tmp, "user")
        for root in (up, user):
            os.makedirs(root)
            put(root, "kit/playbook/a.md", "old\n")
            put(root, "kit/playbook/gone.md", "bye\n")
            put(root, "me/profile.md", "template\n")
            put(root, "jobs/applications.csv", "h\n")
            shutil.copy(os.path.join(ROOT, "kit", "update.sh"), os.path.join(root, "kit", "update.sh"))
            git(root, "init", "-q", "-b", "main")
            git(root, "add", "-A")
            git(root, "commit", "-qm", "init")
        put(up, "kit/playbook/a.md", "new\n")
        put(up, "kit/playbook/added.md", "added\n")
        put(up, "README.es.md", "hola\n")
        put(up, ".github/workflows/ci.yml", "x\n")
        put(up, "me/profile.md", "UPSTREAM CHANGE\n")
        os.remove(os.path.join(up, "kit", "playbook", "gone.md"))
        git(up, "add", "-A")
        git(up, "commit", "-qm", "up")

        put(user, "me/profile.md", "my own words\n")
        put(user, "kit/playbook/a.md", "edited by me\n")
        rc, out = sh(user, up)
        ok(rc != 0 and "uncommitted" in out, f"dirty kit must be refused: {rc} {out}")
        git(user, "checkout", "kit/playbook/a.md")
        git(user, "commit", "-qam", "my profile")

        sub = os.path.join(user, "kit", "playbook")  # works from a subfolder
        p = subprocess.run(["sh", "../update.sh", up], cwd=sub, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        out = p.stdout.decode("utf-8", "replace")
        ok(p.returncode == 0 and "Kit updated" in out, out)
        read = lambda rel: open(os.path.join(user, rel), encoding="utf-8").read()  # noqa: E731
        ok(read("kit/playbook/a.md") == "new\n" and read("kit/playbook/added.md") == "added\n", "changed/added files")
        ok(not os.path.exists(os.path.join(user, "kit", "playbook", "gone.md")), "file deleted upstream must go")
        ok(read("README.es.md") == "hola\n" and os.path.exists(os.path.join(user, ".github", "workflows", "ci.yml")), "docs and .github")
        ok(read("me/profile.md") == "my own words\n", "me/ must not change")
        ok(read("jobs/applications.csv") == "h\n", "jobs/ must not change")

        # the remote exists now: a new address must be used, and a path missing upstream must not break it
        git(user, "commit", "-qm", "updated")
        up2 = os.path.join(tmp, "up2")
        shutil.copytree(up, up2)
        git(up2, "rm", "-q", "README.es.md")
        git(up2, "commit", "-qm", "no es")
        rc, out = sh(user, up2)
        ok(rc == 0 and "Kit updated" in out, out)
        ok(git(user, "remote", "get-url", "upstream")[1].strip() == up2, "remote url was not updated")
        ok(not os.path.exists(os.path.join(user, "README.es.md")), "README.es.md deleted upstream must go")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------- runner ----------

def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")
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
