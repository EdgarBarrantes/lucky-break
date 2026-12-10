#!/usr/bin/env python3
"""Set up or refresh a lucky-break folder from the kit this script lives in.

Usage: python3 install.py [TARGET] [--here | --update]

A non-empty TARGET that is not a kit gets the kit in TARGET/job-search (created) and USE_SUBFOLDER is printed,
with the loose documents that could be a CV found in TARGET. --here uses TARGET itself.
A TARGET that looks like something else (a code project, the home folder, a filesystem root) is left alone:
NOT_HERE is printed, also with --here. An existing job-search kit inside it is still used.

--update refreshes a ready-made folder (job-search.zip, skills in .claude/skills) from the new kit this script lives in,
for example an unpacked newer job-search.zip; me/ and jobs/ are never touched.

TARGET defaults to the current folder. The kit is the folder two levels above this script (a template
copy, or the plugin's install folder). Output is one terse line meant for Claude, not for the person.

Exit codes: 0 done or nothing to do (also USE_SUBFOLDER), 2 a problem (message on stderr), 3 NOT_EMPTY (job-search
exists, has other files and is not a kit) or NOT_HERE (a project or home folder), 4 HAS_CLAUDE_MD (--here only).
"""
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[2]
IGNORABLE = {".git", ".DS_Store", "Thumbs.db", "desktop.ini"}
DOC_EXT = {"pdf", "doc", "docx", "odt", "rtf", "pages"}
TXT_CV_WORDS = ("cv", "resume", "lebenslauf", "curriculum", "vitae")
PROJECT_MARKERS = {".git", "package.json", "pyproject.toml", "Cargo.toml", "go.mod", "pom.xml", "Makefile",
                   "node_modules", ".vscode", ".idea"}
LAST = ("kit/MANIFEST", "kit/VERSION")
TOP_FILES = ("CLAUDE.md", "AGENTS.md", "requirements.txt")
KIT_PREFIXES = ("kit/",)  # a plugin copy keeps examples/ in the plugin; the template route copies them with the repository
KIT_SKIP = ("kit/scripts/bundle.py",)  # builds job-search.zip; a person's folder has no use for it
READ_ME = "READ ME.txt"
READ_ME_TEXT = """This folder holds your job search.
Open it in Claude and say hello: Claude picks up where you left off.
Your finished CVs and letters are in the folder "jobs", then "cv", then "pdf".
The other folders are Claude's working files. There is nothing you need to open.
Make a copy of this whole folder now and then, for example on a USB stick.
"""
DOTFILES = {
    ".gitignore": "__pycache__/\n*.pyc\n.DS_Store\n.env\n.venv/\nvenv/\n*.tmp\n.claude/settings.local.json\n",
    ".gitattributes": "* text=auto eol=lf\n*.pdf binary\n*.ttf binary\n*.png binary\n*.sh text eol=lf\n",
}


class Problem(Exception):
    pass


def read_lines(path):
    try:
        return [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    except OSError as e:
        raise Problem(f"cannot read {path.name}: {e.strerror or e}")


def safe_rel(rel):
    parts = rel.split("/")
    return not (rel.startswith("/") or ".." in parts or ":" in parts[0] or "\\" in rel)


def is_kit_file(rel):
    return rel in TOP_FILES or rel.startswith(KIT_PREFIXES)


def kit_list(manifest_path):
    if not manifest_path.is_file():
        raise Problem("kit/MANIFEST is missing in the kit, so it cannot be copied")
    return [r for r in read_lines(manifest_path)
            if is_kit_file(r) and safe_rel(r) and "__pycache__" not in r and r not in KIT_SKIP]


def version(root):
    p = root / "kit" / "VERSION"
    try:
        return p.read_text(encoding="utf-8").strip() if p.is_file() else None
    except OSError:
        return None


def write_text(path, text):
    with open(str(path), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def put(src, dst, overwrite):
    """Copy one file with its mode bits, always user-writable. Returns True if written. Never overwrites unless asked."""
    if dst.exists() and not overwrite:
        return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():
        try:
            os.chmod(str(dst), stat.S_IMODE(dst.stat().st_mode) | stat.S_IWUSR)
        except OSError:
            pass
    shutil.copyfile(str(src), str(dst))
    try:
        shutil.copymode(str(src), str(dst))
        os.chmod(str(dst), stat.S_IMODE(os.stat(str(dst)).st_mode) | stat.S_IWUSR)
    except OSError:
        pass
    return True


def copy_tree(src_dir, dst_root, base, overwrite=False):
    n = 0
    if not src_dir.is_dir():
        return n
    for dirpath, dirs, files in os.walk(str(src_dir)):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        for f in files:
            s = Path(dirpath) / f
            n += put(s, dst_root / s.relative_to(base), overwrite)
    return n


def is_cv_doc(p):
    """A file that could be the person's CV: a document, or a text file named like one. Never images."""
    ext = p.suffix.lower().lstrip(".")
    if ext in DOC_EXT:
        return True
    return ext == "txt" and any(w in p.name.lower() for w in TXT_CV_WORDS)


def scan(target):
    """Returns (is_empty, documents). Empty means only ignored entries, anything named .claude, and loose documents."""
    docs = []
    for p in sorted(target.iterdir(), key=lambda q: q.name):
        if p.name in IGNORABLE or p.name == ".claude":
            continue
        if p.is_file() and is_cv_doc(p):
            docs.append(p.name)
            continue
        return False, []
    return True, docs


def loose_docs(target):
    """Names of loose documents that could be a CV, sitting directly in target."""
    return sorted(p.name for p in target.iterdir() if p.is_file() and is_cv_doc(p))


def looks_like_something_else(target):
    """A code project, the home folder or a filesystem root: the person's job search does not belong there."""
    if target.parent == target:
        return True
    try:
        if target == Path.home().resolve():
            return True
    except (OSError, RuntimeError):
        pass
    markers = [m for m in PROJECT_MARKERS if (target / m).exists()]
    if markers == [".git"]:
        # a folder with nothing but version control in it is still an empty folder
        return not scan(target)[0]
    return bool(markers)


def copy_kit(target, overwrite):
    """Kit files first; kit/MANIFEST and kit/VERSION last, so an interrupted run is redone in full next time."""
    for rel in kit_list(SOURCE / "kit" / "MANIFEST"):
        if rel in LAST:
            continue
        s = SOURCE.joinpath(*rel.split("/"))
        if s.is_file():
            put(s, target.joinpath(*rel.split("/")), overwrite)
    for rel in TOP_FILES:
        s = SOURCE / rel
        if s.is_file():
            put(s, target / rel, overwrite)
    for name, default in DOTFILES.items():
        dst = target / name
        if not dst.exists():
            s = SOURCE / name
            if s.is_file():
                shutil.copyfile(str(s), str(dst))
            else:
                write_text(dst, default)


def finish_kit(target, overwrite):
    s = SOURCE / "kit" / "MANIFEST"
    put(s, target / "kit" / "MANIFEST", overwrite)
    ver = version(SOURCE)
    if ver:
        (target / "kit").mkdir(exist_ok=True)
        write_text(target / "kit" / "VERSION", ver + "\n")


def git_ready(target):
    """Best effort, never fails. Only a repository created here is touched: nested inside a parent work tree
    it keeps the person's data out of the parent's commits. An existing .git is left alone."""
    git = shutil.which("git")
    if not git or (target / ".git").exists():
        return
    try:
        def g(*a):
            return subprocess.run([git] + list(a), cwd=str(target), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if g("init", "-q").returncode != 0:
            return
        for key, val in (("user.name", "lucky-break"), ("user.email", "lucky-break@localhost")):
            if not g("config", key).stdout.strip():
                g("config", key, val)
    except Exception:  # noqa: BLE001
        return


def vtuple(v):
    try:
        return tuple(int(x) for x in v.split("."))
    except (ValueError, AttributeError):
        return None


def drop_old_examples(target, old_manifest):
    """Versions before 0.3.0 copied examples/ into the person's folder. Remove only the files the old manifest
    listed (never anything the person added), then any folders that are left empty."""
    if not old_manifest.is_file():
        return
    root = target / "examples"
    for rel in read_lines(old_manifest):
        if rel.startswith("examples/") and safe_rel(rel):
            p = target.joinpath(*rel.split("/"))
            try:
                if p.is_file() and not p.is_symlink():
                    p.unlink()
            except OSError:
                pass
    if root.is_dir() and not root.is_symlink():
        for dirpath, _dirs, _files in os.walk(str(root), topdown=False):
            try:
                os.rmdir(dirpath)  # only succeeds when empty
            except OSError:
                pass


def drop_old_skills(target, old_manifest, new_manifest):
    """A newer kit may drop a skill file. Remove only paths under .claude/skills that the OLD manifest listed and the
    NEW one does not: a person's own skill (never listed) is never touched. Then remove skill folders left empty."""
    if not old_manifest.is_file() or not new_manifest.is_file():
        return
    pre = ".claude/skills/"
    new = set(read_lines(new_manifest))
    root = target / ".claude" / "skills"
    for rel in read_lines(old_manifest):
        if rel.startswith(pre) and rel not in new and safe_rel(rel):
            p = target.joinpath(*rel.split("/"))
            try:
                if p.is_file() and not p.is_symlink():
                    p.unlink()
                    d = p.parent
                    while d != root and root in d.parents:
                        d.rmdir()  # only succeeds when empty; stops at the first folder that still has files
                        d = d.parent
            except OSError:
                pass


def refresh(target, old_ver, new_ver, ready_made=False):
    old_manifest = target / "kit" / "MANIFEST"
    old = set(kit_list(old_manifest)) if old_manifest.is_file() else set()
    drop_old_examples(target, old_manifest)
    if ready_made:
        drop_old_skills(target, old_manifest, SOURCE / "kit" / "MANIFEST")
    if not ready_made:
        write_text(target / READ_ME, READ_ME_TEXT)
    new = set(kit_list(SOURCE / "kit" / "MANIFEST"))
    copy_kit(target, overwrite=True)
    if ready_made:
        copy_tree(SOURCE / ".claude" / "skills", target, SOURCE, overwrite=True)
    for rel in sorted(old - new - set(LAST)):
        p = target.joinpath(*rel.split("/"))
        try:
            if p.is_file() and not p.is_symlink():
                p.unlink()
        except OSError:
            pass
    finish_kit(target, overwrite=True)
    print(f"updated: {old_ver} -> {new_ver}")


def existing(target):
    """If target is already a lucky-break folder, bring it up to date and return True."""
    if not ((target / "me" / "profile.md").is_file() and (target / "kit" / "VERSION").is_file()):
        return False
    old_ver, new_ver = version(target), version(SOURCE)
    if old_ver == new_ver:
        print(f"ok: up to date ({new_ver})")
        return True
    a, b = vtuple(old_ver), vtuple(new_ver)
    if a is not None and b is not None and a > b:
        print(f"ok: folder kit is newer ({old_ver} > {new_ver})")
        return True
    refresh(target, old_ver, new_ver)
    return True


def update_ready_made(target):
    """Refresh a folder made from job-search.zip with the kit this script lives in (an unpacked newer zip)."""
    if not all((target / r).is_file() for r in (".claude/skills/setup/SKILL.md", "me/profile.md", "kit/VERSION")):
        raise Problem("--update needs a ready-made lucky-break folder (with .claude/skills, me/ and kit/VERSION)")
    if not (SOURCE / ".claude" / "skills" / "setup" / "SKILL.md").is_file():
        raise Problem("the new kit has no .claude/skills: run --update from an unpacked job-search.zip")
    old_ver, new_ver = version(target), version(SOURCE)
    a, b = vtuple(old_ver), vtuple(new_ver)
    if b is None:
        raise Problem("the new kit has no readable kit/VERSION, so it cannot tell whether it is newer: nothing changed")
    if old_ver == new_ver or (a is not None and b is not None and a > b):
        print(f"ok: nothing to update ({old_ver} here, {new_ver} offered)")
    else:
        refresh(target, old_ver, new_ver, ready_made=True)
    return 0


def setup(target, here, docs=()):
    copy_kit(target, overwrite=not here)
    copy_tree(SOURCE / "me", target, SOURCE)
    copy_tree(SOURCE / "jobs", target, SOURCE)
    finish_kit(target, overwrite=not here)
    if not (target / READ_ME).exists():
        write_text(target / READ_ME, READ_ME_TEXT)
    git_ready(target)
    print(f"set up: lucky-break {version(SOURCE) or '?'} in {target}")
    if docs:
        print("found documents: " + ", ".join(docs))


POINTER = """# Job search (lucky-break)

The folder `job-search` here holds a job search run with the lucky-break plugin.
Only when the person's message is about their own job search (a CV, an application, an interview,
looking for work) or is a bare hello: read `job-search/CLAUDE.md` and work inside `job-search`.
For any other task, ignore this note.
"""


def pointer(target):
    """Leave a short note in the opened folder so later chats find the job-search folder.

    Written only when the folder has no CLAUDE.md of its own. Best effort.
    """
    path = target / "CLAUDE.md"
    if path.exists():
        return
    try:
        write_text(path, POINTER)
    except OSError:
        pass


def main(argv):
    here, update = "--here" in argv, "--update" in argv
    args = [a for a in argv if a not in ("--here", "--update")]
    if len(args) > 1 or any(a.startswith("-") for a in args) or (here and update):
        raise Problem("usage: install.py [TARGET] [--here | --update]")
    target = Path(args[0] if args else ".").expanduser()
    if not (SOURCE / "kit" / "MANIFEST").is_file():
        raise Problem("kit/MANIFEST is missing in the kit, so it cannot be copied")
    if target.exists() and not target.is_dir():
        raise Problem(f"{target} is not a folder")
    if target.exists() and target.resolve() == SOURCE:
        print("ok: this folder is the kit")
        return 0
    if update and not target.is_dir():
        raise Problem(f"{target} does not exist: --update refreshes an existing ready-made folder")
    if not target.exists():
        target.mkdir(parents=True)
    target = target.resolve()
    if update:
        return update_ready_made(target)
    if (target / ".claude" / "skills" / "setup" / "SKILL.md").is_file():
        print("ok: this folder is a template copy; it is updated with kit/update.sh, nothing changed")
        return 0
    if existing(target):
        return 0
    sub = target / "job-search"
    if looks_like_something_else(target):
        if (sub / "me" / "profile.md").is_file():
            existing(sub)
            print("USE_SUBFOLDER: job-search (the job search lives there: work in that folder and read its CLAUDE.md; "
                  "do not ask the person)")
            return 0
        print("NOT_HERE: this folder is a project or the home folder, not a place for a job search; nothing was "
              "changed. Tell the person to make a new empty folder for it and open that")
        return 3
    empty, docs = scan(target)
    if empty:
        setup(target, here=False, docs=docs)
        return 0
    if here:
        note = target / "CLAUDE.md"
        try:
            if note.is_file() and note.read_text(encoding="utf-8") == POINTER:
                note.unlink()
        except OSError:
            pass
        if (target / "CLAUDE.md").exists() or (target / "AGENTS.md").exists():
            print("HAS_CLAUDE_MD: this folder already has its own CLAUDE.md or AGENTS.md, which the kit cannot share; "
                  "use a new subfolder")
            return 4
        setup(target, here=True)
        return 0
    if (sub / "me" / "profile.md").is_file():
        existing(sub)
    else:
        sub_empty = sub.is_dir() and scan(sub)[0]
        if sub.exists() and not sub_empty:
            print("NOT_EMPTY: this folder has other files, and its job-search folder is not a lucky-break folder; "
                  "nothing was changed. Ask the person to open an empty folder")
            return 3
        sub.mkdir(exist_ok=True)
        setup(sub, here=False)
        docs = loose_docs(target)
        if docs:
            print("found documents: " + ", ".join(docs))
    pointer(target)
    print("USE_SUBFOLDER: job-search (the job search lives there: work in that folder and read its CLAUDE.md; "
          "do not ask the person)")
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    try:
        sys.exit(main(sys.argv[1:]))
    except Problem as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(2)
    except OSError as e:
        print(f"error: {e.strerror or e} ({getattr(e, 'filename', '') or ''})", file=sys.stderr)
        sys.exit(2)
