#!/usr/bin/env python3
"""Checks for lucky-break (stdlib only). Run: python3 tools/tests.py

Covers the plugin folder (only allowed file types, no code outside fences, no install or run patterns), the skill,
the templates, the READMEs, the website, the changelog and the ready-made folder builder. Repo-only.
"""
import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugin"
SKILL_DIR = PLUGIN / "skills" / "job-search"
REFS = SKILL_DIR / "references"
EM, EN = chr(0x2014), chr(0x2013)
ALLOWED_EXT = {".md", ".txt", ".json", ".yml", ".yaml", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".svg"}
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".svg"}
FORBIDDEN_NAMES = {"claude.md", "claude.local.md", "agents.md", "hooks.json", "requirements.txt", "makefile",
                   "package.json", "pyproject.toml", "setup.py", "dockerfile", "cargo.toml", "go.mod", "pom.xml", ".mcp.json",
                   "monitors.json", "commands", "agents", "monitors"}
FORBIDDEN_DIRS = {"hooks", "scripts", "bin", ".claude", "commands", "agents", "monitors"}
PLUGIN_JSON_ALLOWED = {"name", "displayName", "version", "description", "author", "homepage", "repository", "license",
                       "keywords", "icon", "supportUrl", "documentationUrl", "privacyPolicyUrl", "termsOfServiceUrl",
                       "categories", "tags", "contributors"}
FORBIDDEN_TEXT = [
    r"\bpip3?\b", r"\bnpm\b", r"\bnpx\b", r"\bcurl\b", r"\bwget\b", r"\bsudo\b", r"\bpython3?\b", r"\bpowershell\b",
    r"\bbash\b", r"\bchmod\b", r"\|\s*(sh|bash)\b", r"download (it )?(and|then) (run|execute|open)",
    r"\binstall(ing|ed|s)? (it|them|the|a|an|any)\b", r"\bexecute\b", r"process\.env", r"\bos\.environ\b",
    r"\$[A-Z_]{3,}", r"\bgit (add|commit|push|init|clone)\b",
]
CODE_START = re.compile(r"^\s*(\$ |#!|import |from \w+ import |def |class |pip |curl |python|sh |npm |sudo |cd |chmod )")
CSV_HEADERS = {
    "jobs/applications.csv": "date_applied,company,role,link,source,contact,location,comp_asked,cv_used,status,last_update,next_step,next_step_date,notes",
    "jobs/prospects.csv": "added,priority,company,role,link,location,pay,why,gaps,status,added_by",
}
# sha256 of line 7 of each root README (the owner's own words, which must stay byte for byte)
LINE7 = {
    "README.md": "0ebd2afb684cca8ecd6fe211395a7db2918828f1aa883da02e375e98d306f067",
    "README.es.md": "4738a09601c6f850bc9f432dcb181d586b71c6b63f8f1c50f071e7a4c4a29206",
    "README.fr.md": "64776167c63d9fb6892c4dbb9cff19b76bd8d539bc539de71487ac0dc16b362f",
    "README.de.md": "e5f956473a18a422cb4936ec23532fda6ce35b2d47a88f67fdb04e75f11ef0ad",
}

results = []


def check(name):
    def deco(fn):
        try:
            fn()
            results.append((name, None))
        except AssertionError as e:
            results.append((name, str(e) or "failed"))
        except Exception as e:  # noqa: BLE001
            results.append((name, f"{type(e).__name__}: {e}"))
        return fn
    return deco


def plugin_files():
    return sorted(p for p in PLUGIN.rglob("*") if p.is_file() or p.is_symlink())


def plugin_md():
    return [p for p in plugin_files() if p.suffix == ".md"]


def fenced_split(text):
    """Yield (line, in_fence) for every line."""
    fence = False
    for line in text.splitlines():
        if line.startswith("```"):
            fence = not fence
            yield line, True
            continue
        yield line, fence


def fences(text):
    out, cur, lang = [], None, ""
    for line in text.splitlines():
        if line.startswith("```"):
            if cur is None:
                cur, lang = [], line[3:].strip()
            else:
                out.append((lang, "\n".join(cur)))
                cur = None
        elif cur is not None:
            cur.append(line)
    return out


def parse_frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    assert m, "no frontmatter"
    data = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        data[k.strip()] = v.strip()
    return data, m.group(1)


def words(s):
    return len(re.findall(r"\S+", s))


@check("plugin: only allowed file types, no forbidden names, no symlinks, no hidden surprises")
def _():
    bad = []
    for p in plugin_files():
        rel = p.relative_to(PLUGIN)
        low = [x.lower() for x in rel.parts]
        if p.is_symlink():
            bad.append(f"symlink {rel}")
        if p.suffix.lower() not in ALLOWED_EXT:
            bad.append(f"type {rel}")
        if p.name.lower() in FORBIDDEN_NAMES:
            bad.append(f"name {rel}")
        if set(low[:-1]) & FORBIDDEN_DIRS or ".." in rel.parts:
            bad.append(f"folder {rel}")
        if p.suffix.lower() not in IMAGE_EXT and p.read_bytes()[:2] == b"#!":
            bad.append(f"shebang {rel}")
        if p.suffix.lower() in IMAGE_EXT and p.stat().st_size > 2_000_000:
            bad.append(f"big image {rel}")
    assert not bad, ", ".join(bad)
    assert (PLUGIN / ".claude-plugin" / "plugin.json").is_file()
    inside = sorted(x.name for x in (PLUGIN / ".claude-plugin").iterdir())
    assert set(inside) <= {"plugin.json", "icon.png"}, inside


@check("plugin: non-image files under 500 KiB together")
def _():
    total = sum(p.stat().st_size for p in plugin_files() if p.suffix.lower() not in IMAGE_EXT)
    assert total < 500 * 1024, total


@check("plugin: no code lines outside fenced blocks, no stray @ in prose")
def _():
    bad = []
    for p in plugin_md():
        for n, (line, fenced) in enumerate(fenced_split(p.read_text(encoding="utf-8")), 1):
            if fenced:
                continue
            if CODE_START.match(line):
                bad.append(f"{p.name}:{n}: {line[:40]}")
            prose = re.sub(r"`[^`]*`", "", line)
            if "@" in prose:
                bad.append(f"{p.name}:{n}: @")
    assert not bad, "; ".join(bad[:8])


@check("plugin: no script-like file names, no indented code, no .. paths, no forbidden entries")
def _():
    bad = []
    names = re.compile(r"\w[\w-]*\.(py|sh|js|ps1|bat|exe)\b", re.I)
    for p in plugin_md():
        for n, (line, fenced) in enumerate(fenced_split(p.read_text(encoding="utf-8")), 1):
            if not fenced:
                m = names.search(line)
                if m:
                    bad.append(f"{p.name}:{n}: script name {m.group(0)}")
                if re.match(r"^( {4,}|\t)", line) and re.search(r"[;{}=<>]|^\s+\w+\(", line):
                    bad.append(f"{p.name}:{n}: indented code")
            if re.search(r"\.\./|/\.\.(?!\.)|\\\.\.", line):
                bad.append(f"{p.name}:{n}: .. path")
    for p in plugin_files():
        for part in p.relative_to(PLUGIN).parts:
            if part.lower() in {".mcp.json", "hooks", "commands", "agents", "monitors"}:
                bad.append(f"entry {part}")
    manifest = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    for key in ("hooks", "commands", "agents", "monitors", "mcpServers", "lspServers"):
        assert key not in manifest, key
    assert not bad, "; ".join(bad[:8])


@check("plugin: no install, download-and-run or environment-reading patterns")
def _():
    bad = []
    for p in plugin_files():
        if p.suffix.lower() in IMAGE_EXT:
            continue
        text = p.read_text(encoding="utf-8")
        for pat in FORBIDDEN_TEXT:
            m = re.search(pat, text, re.I if not pat.startswith(r"\$") else 0)
            if m:
                bad.append(f"{p.name}: {m.group(0)}")
    assert not bad, "; ".join(bad[:8])


@check("skill: frontmatter parses, description quoted, at most 80 words, covers a bare greeting")
def _():
    text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    data, raw = parse_frontmatter(text)
    assert data.get("name") == "job-search"
    d = data.get("description", "")
    assert d.startswith('"') and d.endswith('"'), "description must be in double quotes"
    assert words(d) <= 80, words(d)
    assert "bare greeting" in d and "empty folder" in d, d
    for p in plugin_md():
        t = p.read_text(encoding="utf-8")
        if t.startswith("---\n"):
            _, fm = parse_frontmatter(t)
            for line in fm.splitlines():
                k, _, v = line.partition(":")
                v = v.strip()
                if (": " in v or "#" in v) and not (v.startswith('"') and v.endswith('"')):
                    raise AssertionError(f"{p.name}: unquoted value for {k}")


@check("skill: SKILL.md under 2000 words")
def _():
    n = words((SKILL_DIR / "SKILL.md").read_text(encoding="utf-8"))
    assert n <= 2000, n


@check("skill: every reference file is named in SKILL.md and every named file exists")
def _():
    named = set(re.findall(r"references/([A-Za-z0-9_-]+\.md)", (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")))
    have = {p.name for p in REFS.glob("*.md")}
    assert named == have, f"named only: {sorted(named - have)}; unnamed: {sorted(have - named)}"
    assert all(p.suffix == ".md" for p in REFS.iterdir())


@check("templates: CV and letter HTML are self-contained, have @page, no script or external request")
def _():
    for name in ("cv-template.md", "letter-template.md"):
        blocks = [b for lang, b in fences((REFS / name).read_text(encoding="utf-8")) if lang == "html"]
        assert len(blocks) == 1, name
        h = blocks[0]
        low = h.lower()
        assert "<script" not in low and "http" not in low and "@page" in h, name
        for bad in ("<link", "@import", "url(", "src=", "<img", "<table", "<iframe", "<form"):
            assert bad not in low, f"{name}: {bad}"
        assert 'lang="' in h and "<title>" in h and 'charset="utf-8"' in h, name
        assert h.count("<h2") == h.count("</h2>") and h.count("<ul") == h.count("</ul>")
        page = re.search(r"@page\s*\{([^}]*)\}", h).group(1)
        assert re.search(r"margin:\s*0\s*;?\s*$", page.strip()) and page.count("margin") == 1, f"{name}: @page margin must be 0"
        assert 'class="page"' in h and "box-decoration-break: clone" in h and "padding:" in h, name
        stem = "Firstname_Lastname_CV" if name.startswith("cv") else "Firstname_Lastname_Letter_Company"
        assert f"<title>{stem}</title>" in h, f"{name}: title must be the file stem"


@check("templates: CSV headers are exact, in folder-templates.md and apply.md")
def _():
    text = (REFS / "folder-templates.md").read_text(encoding="utf-8")
    apply_text = (REFS / "apply.md").read_text(encoding="utf-8")
    for path, header in CSV_HEADERS.items():
        i = text.index("## " + path)
        block = fences(text[i:])[0]
        assert block[0] == "csv" and block[1].strip() == header, path
        assert header in apply_text.replace("`", ""), f"apply.md columns for {path}"
    prof = text[text.index("## me/profile.md"):]
    assert "setup: not started" in prof


@check("text: no em or en dashes in tracked text")
def _():
    bad = []
    for p in ROOT.rglob("*"):
        if not p.is_file() or ".git" in p.parts or "dist" in p.parts or p.name in ("tests.py", "lucky-break-brief.md"):
            continue
        if p.suffix.lower() in {".md", ".json", ".yml", ".yaml", ".html", ".css", ".txt", ".py", ".csv"}:
            t = p.read_text(encoding="utf-8", errors="ignore")
            if EM in t or EN in t:
                bad.append(str(p.relative_to(ROOT)))
    assert not bad, ", ".join(bad)


@check("plugin.json: allowed fields only, version equals the changelog's top version")
def _():
    data = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    extra = set(data) - PLUGIN_JSON_ALLOWED
    assert not extra, sorted(extra)
    assert data["name"] == "lucky-break" and "network" not in data
    top = re.search(r"^## (\d+\.\d+\.\d+)", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M).group(1)
    assert data["version"] == top, (data["version"], top)
    icon = PLUGIN / data["icon"]
    assert icon.is_file()


@check("marketplace.json: lists the plugin with source ./plugin")
def _():
    data = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    assert [p["source"] for p in data["plugins"]] == ["./plugin"]
    assert not (ROOT / ".claude-plugin" / "plugin.json").exists()


@check("plugin README: at least 40 words, one-line add command in a fence, LICENSE.txt and PRIVACY present")
def _():
    rd = (PLUGIN / "README.md").read_text(encoding="utf-8")
    assert words(rd) >= 40
    assert "/plugin install lucky-break --marketplace EdgarBarrantes/lucky-break" in "\n".join(b for _, b in fences(rd))
    assert (PLUGIN / "LICENSE.txt").is_file() and not (PLUGIN / "LICENSE").exists() and (PLUGIN / "PRIVACY.md").is_file()


@check("root READMEs: four languages alike, line 7 intact, 200 to 320 words")
def _():
    names = ["README.md", "README.es.md", "README.fr.md", "README.de.md"]
    shapes, urls = [], []
    for n in names:
        t = (ROOT / n).read_text(encoding="utf-8")
        lines = t.split("\n")
        assert lines[6].strip() and lines[7] == "", n
        h = hashlib.sha256(lines[6].encode("utf-8")).hexdigest()
        if n in LINE7 and LINE7[n] != "skip":
            assert h == LINE7[n], f"{n} line 7 changed"
        body = "\n".join(lines[7:])
        assert 200 <= words(body) <= 320, (n, words(body))
        shapes.append((t.count("\n## "), len(re.findall(r"^\d\. ", t, re.M)), len(re.findall(r"^- ", t, re.M))))
        urls.append(sorted(set(re.findall(r"\]\((https?://[^)]+)\)", "\n".join(lines[7:])))))
        assert "PRIVACY.md" in t and "CONTRIBUTING.md" in t and "EdgarBarrantes/lucky-break" in t
    assert len(set(shapes)) == 1, shapes
    assert all(u == urls[0] for u in urls), "links differ between languages"


@check("website: four pages alike, no Python, no stale links, same ids")
def _():
    pages = ["docs/index.html", "docs/es/index.html", "docs/fr/index.html", "docs/de/index.html"]
    sig = []
    for p in pages:
        t = (ROOT / p).read_text(encoding="utf-8")
        assert "python" not in t.lower(), p
        assert "examples/" not in t, p
        assert "download/lucky-break.zip" not in t, p
        ids = re.findall(r'\bid="([^"]+)"', t)
        sig.append((ids, t.count("<h3>"), t.count("<li>"), t.count('class="phone"'), t.count("<section")))
    assert all(s == sig[0] for s in sig), sig


@check("sample CV: a faithful instance of the CV template, linked from the four pages")
def _():
    tpl = [b for lang, b in fences((REFS / "cv-template.md").read_text(encoding="utf-8")) if lang == "html"][0]
    s = (ROOT / "docs" / "sample-cv.html").read_text(encoding="utf-8")
    css = lambda x: re.search(r"<style>.*?</style>", x, re.S).group(0)
    assert css(s) == css(tpl), "style differs from the template"
    assert "<title>Claire_Lefevre_CV</title>" in s and "<script" not in s and "http" not in s
    for p in ("docs/index.html", "docs/es/index.html", "docs/fr/index.html", "docs/de/index.html"):
        assert "sample-cv.html" in (ROOT / p).read_text(encoding="utf-8"), p


@check("print: the headers-and-footers hint is in the CV, letter, README text and the four pages")
def _():
    for p in ("plugin/skills/job-search/references/cv.md", "plugin/skills/job-search/references/letters.md",
              "plugin/skills/job-search/references/folder-templates.md"):
        assert "Headers and footers" in (ROOT / p).read_text(encoding="utf-8"), p
    for p in ("docs/index.html", "docs/es/index.html", "docs/fr/index.html", "docs/de/index.html"):
        assert "&quot;" in (ROOT / p).read_text(encoding="utf-8") and re.search(r"Headers and footers|Encabezados y pies|En-t.tes et pieds|Kopf- und Fu", (ROOT / p).read_text(encoding="utf-8")), p


@check("bundle: builds, is deterministic, holds no forbidden paths")
def _():
    sys.path.insert(0, str(ROOT / "tools"))
    import bundle
    import zipfile
    with tempfile.TemporaryDirectory() as d:
        a, b = Path(d) / "a.zip", Path(d) / "b.zip"
        bundle.build(a)
        bundle.build(b)
        assert a.read_bytes() == b.read_bytes(), "not deterministic"
        names = zipfile.ZipFile(a).namelist()
    assert "CLAUDE.md" in names and ".claude/skills/job-search/SKILL.md" in names
    assert "me/profile.md" in names and "jobs/applications.csv" in names and "READ ME.txt" in names
    for n in names:
        parts = n.split("/")
        assert ".." not in parts and not n.startswith("/"), n
        assert not n.endswith((".py", ".sh", ".json")) and "hooks" not in parts, n
        assert not n.startswith(("examples", "docs", "tools", "plugin")), n
    assert all(not n.startswith("job-search/") for n in names), "wrapper folder"


def main():
    failed = 0
    for name, err in results:
        print(("ok    " if err is None else "FAIL  ") + name + ("" if err is None else f"\n      {err}"))
        failed += err is not None
    print(f"\n{len(results) - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
