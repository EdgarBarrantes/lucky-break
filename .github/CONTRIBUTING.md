# Contributing to lucky-break

Thank you for helping. A few rules keep the kit safe and simple.

## Never share personal data here
Issues and pull requests are public. Do not paste a real CV, profile or fact bank. Use made-up details or the people in `examples/`.

## What goes where
- `me/` and `jobs/` hold a person's own data. In this repository they contain only empty templates. Keep them that way.
- Everything else is the kit (written for people who are not programmers: keep the READMEs' main flow free of jargon): `CLAUDE.md` (what Claude follows), `.claude/skills/`, `kit/playbook/`, `kit/scripts/`, `examples/`.
- Every example person is fictional: invented employers, `example.com` addresses, phone numbers that cannot exist.

## Before you open a pull request
1. `pip install -r requirements.txt`
2. `python3 kit/tests/run.py` must end with `0 failed`.
3. If you added or removed a kit file, run `python3 kit/tests/run.py --write-manifest`. The updater uses `kit/MANIFEST` to know which files belong to the kit.
4. No em dashes or en dashes in any file (CV parsers mangle them, and a check enforces it).
5. Scripts stay small: Python 3.9 or newer, the standard library plus `reportlab` and `pypdf`.

## Three routes
The kit reaches a person three ways. The main one is the ready-made folder: `kit/scripts/bundle.py` builds `dist/job-search.zip`, `install.py --update` refreshes it and `kit/playbook/updating.md` tells Claude how. The other two: as a template copy (GitHub, updated with `kit/update.sh`) or as the plugin, where `kit/scripts/install.py` copies the kit files listed in `kit/MANIFEST` that start with `kit/`, plus the top-level manual files, a generated `READ ME.txt` and the empty `me/` and `jobs/`, into the person's folder. `examples/` stays in the plugin (skills refer to it as `${CLAUDE_SKILL_DIR}/../../../examples/`), and an update removes an `examples/` an old version installed. Keep both working, bump `kit/VERSION` and `.claude-plugin/plugin.json` together, and keep the "Folder first" paragraph identical in all five skills. A folder with other files gets `job-search` inside it (`USE_SUBFOLDER`) and a short pointer `CLAUDE.md` in the opened folder, written only when it has none, worded so it cannot take over unrelated work. A code project or the home folder is never used: `install.py` prints `NOT_HERE` and changes nothing.

## Making a release
Bump `kit/VERSION` and `.claude-plugin/plugin.json`, add a section to `CHANGELOG.md`, and run the tests. Then build both zips and attach both to the release (the website links to `releases/latest/download/` for each, so the file names matter):
- `git archive --format=zip -o dist/lucky-break.zip HEAD` for the plugin.
- `python3 kit/scripts/bundle.py` for the ready-made folder (`dist/job-search.zip`). `dist/` is not tracked.

## Adding a CV language
A language needs all of these:
- An entry in the `LANGS` table in `kit/scripts/cv.py` with the headings a recruiter in that language expects.
- Stop words in `kit/scripts/facts.py`, so the fact search works.
- The month table in `kit/scripts/check.py`, when the language writes months in lower case.
- A note in `kit/playbook/languages.md` (conventions by country), and if you can, an example person under `examples/`.
- The language lists in the four READMEs, in `CLAUDE.md` and in the skills.
- Tests, next to the existing language tests.

## The start-up hook
`hooks/hooks.json` runs one plain `echo` of a fixed note at session start. It is a plain `echo` on purpose: it must work in bash and in Windows PowerShell with no Python, and the plugin validator accepts no command substitution, no variables other than `${CLAUDE_PLUGIN_ROOT}`, no wildcards and no inline programs, so the note may hold only plain ASCII without quotes, `$`, backticks, backslashes or shell characters.
The tests check the text and run it through `sh`; a CI step on Windows runs it with PowerShell and bash. `install.py` does not copy `hooks/` into a person's folder.

## Changing what Claude does
Instructions in `CLAUDE.md` are read in every session, so keep them short. Details belong in the skill or the playbook file for that step. If you change behaviour, say in the pull request how you tried it (which fictional person, what you said, what Claude did).

## Ideas for later
- A table-layout CV with the dates in a left column.
- A shorter set of instructions per chat.
