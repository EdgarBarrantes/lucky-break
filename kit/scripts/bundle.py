#!/usr/bin/env python3
"""Build dist/job-search.zip: a ready-made job-search folder, for people who do not use the plugin.

Usage: python3 kit/scripts/bundle.py [OUTPUT.zip]

The zip has no top-level folder, so Windows "Extract all" and a double-click on a Mac both make one folder
named like the zip (job-search). It holds what install.py gives a person (the manual, the kit, empty me/
and jobs/, READ ME.txt, .gitignore, requirements.txt) plus the five skills in .claude/skills, so the folder
carries the purpose by itself and works with no plugin. Never in it: .git, examples, the plugin files,
hooks, docs, READMEs and this script. Same input, same bytes: entries are sorted, timestamps fixed.
Prints the size and the number of entries. Exit 2 with a message on a problem.

Allowlist: me/, jobs/ and .claude/skills ship only template files. In a git checkout those are the files
`git ls-files` reports (git is only read); with no git, or outside a checkout, a fixed list (TEMPLATE_FILES).
Any other file under those three paths (untracked, ignored, or not in the list) stops the build with exit 2,
so a stray personal file can never end up in a public zip. A tracked file under me/ or jobs/ that has
uncommitted changes stops it too. kit/tests/ is left out (nothing a job seeker runs needs it), and the
bundle's kit/MANIFEST does not list it.
"""
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import install  # noqa: E402  (same folder; supplies the file list and the READ ME text)

ROOT = install.SOURCE
STAMP = (2020, 1, 1, 0, 0, 0)
MAX_BYTES = 256 * 1024
READ_ME_START = "To start: open this folder in the Claude app (the Code tab) and say hello. Nothing else needs to be installed.\n"
GUARDED = (".claude/skills", "me", "jobs")
LEFT_OUT = ("kit/tests/",)
TEMPLATE_FILES = (
    ".claude/skills/apply/SKILL.md", ".claude/skills/cv/SKILL.md", ".claude/skills/prep/SKILL.md",
    ".claude/skills/scout/SKILL.md", ".claude/skills/setup/SKILL.md",
    "jobs/STATUS.md", "jobs/applications.csv", "jobs/companies/.gitkeep", "jobs/cv/pdf/.gitkeep",
    "jobs/postings/.gitkeep", "jobs/prep/.gitkeep", "jobs/prospects.csv",
    "me/cv.json", "me/facts.md", "me/lessons.md", "me/profile.md", "me/source/.gitkeep", "me/voice.md",
)
SKIP_NAMES = {"__pycache__", ".DS_Store", "Thumbs.db", "desktop.ini"}


def walk(rel_dir):
    base = ROOT.joinpath(*rel_dir.split("/"))
    out = []
    for dirpath, dirs, files in os.walk(str(base)):
        dirs[:] = [d for d in dirs if d not in SKIP_NAMES]
        for f in files:
            if f not in SKIP_NAMES and not f.endswith(".pyc"):
                out.append(Path(dirpath, f).relative_to(ROOT).as_posix())
    return out


def fail(msg):
    print(msg, file=sys.stderr)
    sys.exit(2)


def refuse(why, files):
    fail("error: " + why + ", ".join(sorted(files)) + ". Move or delete them, or commit them if they belong to the template.")


def git_files():
    """The tracked files under the guarded paths, or None when git is missing or ROOT is not a checkout's top.
    Read-only: ls-files and status only. Exits 2 for a stray file or an edited template file."""
    git = shutil.which("git")
    if not git:
        return None

    def g(*a):
        return subprocess.run([git, "-C", str(ROOT)] + list(a), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        top = g("rev-parse", "--show-toplevel")
        if top.returncode != 0 or Path(top.stdout.decode("utf-8", "replace").strip()).resolve() != ROOT:
            return None
        tracked = g("ls-files", "-z", "--", *GUARDED)
        stray = g("ls-files", "-z", "--others", "--", *GUARDED)  # untracked AND ignored
        dirty = g("status", "--porcelain", "-z", "--untracked-files=no", "--", "me", "jobs")
    except OSError:
        return None
    if tracked.returncode != 0 or stray.returncode != 0 or dirty.returncode != 0:
        return None
    extra = [f for f in stray.stdout.decode("utf-8", "replace").split("\0")
             if f and Path(f).name not in SKIP_NAMES and not f.endswith(".pyc")]
    if extra:
        refuse("untracked or ignored files under me/, jobs/ or .claude/skills would ship: ", extra)
    edited = [f[3:] for f in dirty.stdout.decode("utf-8", "replace").split("\0") if len(f) > 3]
    if edited:
        refuse("tracked files under me/ or jobs/ have uncommitted changes (a template file must be as committed): ", edited)
    return [f for f in tracked.stdout.decode("utf-8", "replace").split("\0") if f]


def allowed_files():
    """The files under me/, jobs/ and .claude/skills that may ship."""
    tracked = git_files()
    if tracked is not None:
        return sorted(tracked)
    found = set()
    for d in GUARDED:
        found |= set(walk(d))
    extra = found - set(TEMPLATE_FILES)
    if extra:
        refuse("not a git checkout, and these files under me/, jobs/ or .claude/skills are not template files: ", extra)
    return sorted(f for f in TEMPLATE_FILES if (ROOT / f).is_file())


def read_me():
    drop = "Open it in Claude and say hello: Claude picks up where you left off.\n"
    if drop not in install.READ_ME_TEXT:
        fail("error: install.READ_ME_TEXT changed; update bundle.read_me")
    return READ_ME_START + install.READ_ME_TEXT.replace(drop, "")


def entries():
    """{path in the zip: (bytes, mode)}."""
    names = {r for r in install.kit_list(ROOT / "kit" / "MANIFEST") if not r.startswith(LEFT_OUT)}
    names |= {r for r in install.TOP_FILES if (ROOT / r).is_file()}
    names.add(".gitignore")
    names |= set(allowed_files())
    names.add("kit/VERSION")
    names.add("kit/MANIFEST")
    out = {}
    for rel in sorted(names):
        p = ROOT.joinpath(*rel.split("/"))
        if not p.is_file():
            if rel == ".gitignore":
                out[rel] = (install.DOTFILES[rel].encode("utf-8"), 0o644)
                continue
            fail(f"error: {rel} is listed but missing")
        mode = 0o755 if os.access(str(p), os.X_OK) and rel.endswith((".sh", ".py")) else 0o644
        out[rel] = (p.read_bytes(), mode)
    manifest = out["kit/MANIFEST"][0].decode("utf-8").splitlines()
    kept = "\n".join(m for m in manifest if not m.startswith(LEFT_OUT)) + "\n"
    out["kit/MANIFEST"] = (kept.encode("utf-8"), 0o644)
    out["READ ME.txt"] = (read_me().encode("utf-8"), 0o644)
    return out


def build(dest):
    files = entries()
    profile = files["me/profile.md"][0].decode("utf-8")
    if "setup: not started" not in profile:
        fail("error: me/profile.md is not the empty template (setup: not started); a bundle must hold no personal data")
    big = [r for r, (b, _m) in files.items() if len(b) > MAX_BYTES]
    if big:
        fail(f"error: over 256 KiB: {big}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(str(dest), "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for rel in sorted(files):
            data, mode = files[rel]
            info = zipfile.ZipInfo(rel, STAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = (0o100000 | mode) << 16
            z.writestr(info, data)
    return len(files), dest.stat().st_size


def main(argv):
    if len(argv) > 1:
        fail("usage: bundle.py [OUTPUT.zip]")
    dest = Path(argv[0]) if argv else ROOT / "dist" / "job-search.zip"
    n, size = build(dest)
    print(f"{dest}: {n} entries, {size / 1024:.0f} KiB")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
