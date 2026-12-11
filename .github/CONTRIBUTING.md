# Contributing to lucky-break

Thank you for helping. A few rules keep the kit safe and simple.

Contents: [Installing](#installing-other-ways) | [What the plugin runs on its own](#what-the-plugin-runs-on-its-own) | [Updating](#updating) | [What the folder holds](#what-the-folder-holds) | [The scripts](#the-scripts) | [What has been tested](#what-has-been-tested) | [Rules for contributors](#never-share-personal-data-here)

## Installing, other ways
The main route is the ready-made folder in the README (`job-search.zip`). These are the others.

### As a plugin, in the Claude desktop app
Click **Customize**, then **Plugins**, then **Add**, then **Add marketplace**. Type `EdgarBarrantes/lucky-break` and confirm, then click **Install** next to **lucky-break**. With the plugin you start in an empty folder: make a new folder called `job-search`, choose it in the **Code** tab and say hello.

If adding by name is not offered on your computer: open **Releases** on the repository page, download `lucky-break.zip`, then click **Customize**, **Plugins**, **Add**, **Upload plugin** and choose that file.

### As a plugin, in a terminal
In Claude Code: `/plugin marketplace add EdgarBarrantes/lucky-break`, then `/plugin install lucky-break@lucky-break`. Make an empty folder, `cd` into it, run `claude` and say "help me find a job". If the folder you open already has other files, everything goes into a `job-search` folder inside it, with a short `CLAUDE.md` pointer note outside.

### As a template (your own private copy on GitHub)
For Claude Code on the web (it needs a GitHub repository, a project folder stored on GitHub), or a backup in your own private repository.
1. On the repository page, click the green **Use this template** button, then **Create a new repository**. Name it, choose **Private**, and click **Create repository**. Do not use **Fork**: a fork of a public repository cannot be made private, and this copy will hold your personal data (phone number, pay expectations, private notes).
2. Open your copy in Claude Code: on the web at claude.ai/code (it asks you to connect your GitHub account), in the desktop app (Code tab), or in a terminal (`git clone` your repository, `cd` into it, run `claude`).
3. Say "help me find a job".

On the web, Claude's work may be saved to a separate branch (a parallel version of your files); at the end of a chat Claude asks you to merge it. Before it pushes, Claude is told to check that your repository is private. On the web, work that has not been pushed is lost when the session ends.

## What the plugin runs on its own
At the start of each chat the plugin prints one fixed note (a plain `echo`: no program, no network) that tells Claude what an empty folder or a job-search folder means. In other folders the note says it does not apply. Nothing else runs without you asking. The technical details are under "The start-up hook" below.

## Updating
- **Ready-made folder:** open it in Claude and say "update lucky-break" (Claude asks first), or download `job-search.zip` again, unpack it and copy your `me` and `jobs` folders into the new folder.
- **Plugin:** update it in Claude (**Customize**, then **Plugins**), or in a terminal `/plugin update lucky-break@lucky-break`. The next time you chat in your folder, Claude brings its own files up to date.
- **Template:** ask Claude to update the kit, or run `sh kit/update.sh` yourself. It replaces the kit's own files and keeps files you added. Edits you made to kit files are replaced, so put your own rules in `me/profile.md`. It stops if kit files have unsaved changes and leaves the result staged for you to review (`git diff --cached`). If your copy came from elsewhere: `sh kit/update.sh <address>`.

An update never touches `me/` or `jobs/`. New versions are listed in `CHANGELOG.md`.

## What the folder holds
```
me/          your data: profile, fact bank, voice, base CV, lessons, files you shared
jobs/        status notes, tracker CSVs, CV variants and PDFs, postings, company notes, prep
kit/         the scripts and the playbook Claude follows
.claude/     the skills: setup, apply, cv, scout, prep (template copy only)
examples/    fictional examples: Maya, Lucía, Claire, Jonas (template copy only)
```
A plugin folder holds only `CLAUDE.md`, `AGENTS.md`, `requirements.txt`, `READ ME.txt`, `kit/`, `me/` and `jobs/`; the skills and `examples/` stay in the plugin.

## The scripts
Plain Python (`pip install -r requirements.txt`; Claude does this for the person). Without Python the CV opens in the browser and is saved as a PDF from there.
- `cv.py` builds a one-column PDF that applicant tracking systems (ATS, the software employers use to screen CVs) read well.
- `letter.py` builds a one-page letter.
- `check.py` checks what ATS parsers and AI screeners trip on.
- `facts.py` searches the fact bank against a posting.
- `tracker.py` keeps the applications and prospects CSVs (open them in a spreadsheet app, keep the header row). Google Sheets for the tracker also works: say so during setup.

## What has been tested
Claude Code in a terminal on Linux, and automated tests on Windows and Linux. The desktop app and Cowork follow the same plugin system but have had less testing. A first tester's notes are very welcome on the [issues page](https://github.com/EdgarBarrantes/lucky-break/issues).

Regular searches ("look for new jobs for me every Monday and Thursday") need the Claude desktop app's scheduled tasks; Claude offers it once.

## Never share personal data here
Issues and pull requests are public. Do not paste a real CV, profile or fact bank. Use made-up details or the people in `examples/`.

## What goes where
- `me/` and `jobs/` hold a person's own data. In this repository they contain only empty templates. Keep them that way.
- Everything else is the kit (written for people who are not programmers: keep the READMEs short and free of jargon): `CLAUDE.md` (what Claude follows), `.claude/skills/`, `kit/playbook/`, `kit/scripts/`, `examples/`.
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
