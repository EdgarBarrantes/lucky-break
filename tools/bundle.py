#!/usr/bin/env python3
"""Build dist/job-search.zip (a ready-made job-search folder for people who are handed the folder directly) and
dist/lucky-break-plugin.zip (the plugin folder at the zip root, for Customize, Plugins, Upload plugin).

Usage: python3 tools/bundle.py [OUTPUT.zip]   (with an argument, builds only the ready-made folder there)

Repo-only: this file is never part of the plugin folder. The zip has no wrapper folder, so unpacking it
makes one folder named like the zip. It holds the skill in .claude/skills/job-search/, a short CLAUDE.md that
says this folder is a job search and to follow that skill, the empty me/ and jobs/ templates (taken from
plugin/skills/job-search/references/folder-templates.md, so there is one source) and READ ME.txt.

Allowlist only: the skill folder may hold SKILL.md and Markdown files in references/; anything else stops the
build with exit 2. Same input, same bytes: entries are sorted, timestamps and modes are fixed.
"""
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugin"
SKILL = ROOT / "plugin" / "skills" / "job-search"
PLUGIN_EXT = {".md", ".txt", ".json", ".yml", ".yaml", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".svg"}
TEMPLATES = SKILL / "references" / "folder-templates.md"
STAMP = (2020, 1, 1, 0, 0, 0)
FORBIDDEN_PARTS = {"__pycache__", ".git", ".DS_Store"}

CLAUDE_MD = """# Job search

This folder is one person's job search. For every message, whatever it says (a greeting, a question, a link),
follow the skill in `.claude/skills/job-search/SKILL.md` and the files it points to. Do not write any other
instruction file here and do not use git.
"""

NOTES = {
    "me/source/notes.txt": "Files you gave Claude (an old CV, a LinkedIn export) are kept here.",
    "jobs/cv/notes.txt": "Your CVs go here. Double-click one to open it in your browser.",
    "jobs/letters/notes.txt": "Your cover letters go here.",
    "jobs/postings/notes.txt": "Saved job postings and drafts go here.",
    "jobs/prep/notes.txt": "Interview preparation notes go here.",
}


def fail(msg):
    print("error: " + msg, file=sys.stderr)
    sys.exit(2)


def skill_files():
    """Every file of the skill, relative to the skill folder; stops on anything unexpected."""
    if not SKILL.is_dir():
        fail(f"{SKILL} not found")
    out = []
    for p in sorted(SKILL.rglob("*")):
        if p.is_dir():
            continue
        rel = p.relative_to(SKILL)
        parts = set(rel.parts)
        if parts & FORBIDDEN_PARTS or p.is_symlink():
            fail(f"unexpected file in the skill folder: {rel}")
        ok = rel.as_posix() == "SKILL.md" or (rel.parent.as_posix() == "references" and rel.suffix == ".md")
        if not ok:
            fail(f"unexpected file in the skill folder: {rel}")
        out.append(rel)
    if not out:
        fail("the skill folder is empty")
    return out


def templates():
    """path -> text, from the first fenced block after each '## path' heading of folder-templates.md."""
    found = {}
    head = None
    buf = None
    for line in TEMPLATES.read_text(encoding="utf-8").splitlines(keepends=True):
        if buf is not None:
            if line.startswith("```"):
                if head and head not in found:
                    found[head] = "".join(buf)
                buf = None
            else:
                buf.append(line)
        elif line.startswith("```"):
            buf = []
        elif line.startswith("## "):
            head = line[3:].strip()
    need = ["me/profile.txt", "me/facts.txt", "me/voice.txt", "me/lessons.txt", "jobs/STATUS.txt",
            "jobs/applications.csv", "jobs/prospects.csv", "READ ME.txt"]
    for n in need:
        if n not in found:
            fail(f"template for {n} not found in folder-templates.md")
    return {n: found[n] for n in need}


def entries():
    items = {}
    for rel in skill_files():
        items[".claude/skills/job-search/" + rel.as_posix()] = (SKILL / rel).read_bytes()
    items["CLAUDE.md"] = CLAUDE_MD.encode("utf-8")
    for name, text in templates().items():
        items[name] = text.encode("utf-8")
    for name, text in NOTES.items():
        items[name] = (text + "\n").encode("utf-8")
    return items


def build(out):
    return write_zip(out, entries())


def plugin_entries():
    """Every file of plugin/, relative to it; allowlist of file types, stops on anything else."""
    items = {}
    for p in sorted(PLUGIN.rglob("*")):
        if p.is_dir():
            continue
        rel = p.relative_to(PLUGIN)
        if set(rel.parts) & FORBIDDEN_PARTS or p.is_symlink() or ".." in rel.parts or p.suffix.lower() not in PLUGIN_EXT:
            fail(f"unexpected file in the plugin folder: {rel}")
        items[rel.as_posix()] = p.read_bytes()
    if "skills/job-search/SKILL.md" not in items or ".claude-plugin/plugin.json" not in items:
        fail("the plugin folder is incomplete")
    return items


def write_zip(out, items):
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name in sorted(items):
            zi = zipfile.ZipInfo(name, STAMP)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            zi.create_system = 3
            z.writestr(zi, items[name])
    return len(items)


def build_plugin(out):
    return write_zip(out, plugin_entries())


def main():
    if len(sys.argv) > 1:
        out = Path(sys.argv[1])
        print(f"{out}: {build(out)} entries")
        return
    for out, fn in ((ROOT / "dist" / "job-search.zip", build), (ROOT / "dist" / "lucky-break-plugin.zip", build_plugin)):
        n = fn(out)
        print(f"{out}: {out.stat().st_size} bytes, {n} entries")


if __name__ == "__main__":
    main()
