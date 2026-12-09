# Changelog

## 0.3.0 (2026-12-09)

- The plugin is self-contained. Install it, open any empty folder in Claude Code and say "set me up": the skills run `kit/scripts/install.py`, which puts the manual, scripts, playbook and empty `me/` and `jobs/` into that folder. No GitHub account, git or template needed. After a plugin update the same script refreshes the kit's own files and never touches `me/` or `jobs/`. The template route works as before.
- A folder with other files in it is never filled silently: Claude proposes a `job-search` subfolder (or an empty folder), and a folder that already has its own `CLAUDE.md` or `AGENTS.md` is never used.
- `kit/VERSION` holds the kit version. `kit/update.sh` now says so and does nothing in a plugin copy.
- Folders that are not git repositories: Claude starts git quietly if it is installed and skips commits if not; the files are saved either way.
- Tests for `install.py` and the skills' "Folder first" paragraph.
- Changes from the tester round: a folder with other files now gets a `job-search` subfolder automatically (no question; `NOT_EMPTY` only if `job-search` itself is taken); `cv.py --open` shows the finished PDF on screen and the person is told where it is in plain steps; the letter is also saved as plain text next to the CV; `tracker.py add --applied` takes the day it was sent.
- Setup: a stricter first reply (greeting, two sentences, at most 3 questions), a ready answer about data and cost, and a setup skill that also triggers on a first message about looking for work or about privacy.
- Conversation rules: at most 3 questions per message, stop when they are tired, each reminder or offer once (recorded in the status file), a longer never-say list (script, tool, program, "the kit"...), status words spoken in the person's language, no weekday or date without `date`.
- Records: hedged facts are `check`, no coined job titles, private matters carry no detail (not even a year), later answers update gap notes, status and the `setup:` line, a saved posting is not an application and nothing is "sent" before the person says so.
- CV languages: Italian, Portuguese and Dutch headings (`"lang"`: `it`, `pt`, `nl`) with notes for Italy, Portugal and Brazil, and the Netherlands; two CV formatting rules (no nested brackets in date lines, lower-case months). Interview practice gives feedback after each answer.

## 0.2.0 (2026-12-09)

- Languages: Claude talks to the person in their language; CVs and applications are in the posting's language; one base CV per language (`--base`). `"lang"` in cv.json sets CV headings in English, Spanish, French and German (French uses "Expérience professionnelle" and a space before the colon in labels), and `"headings"` sets any other language by hand. New playbook `kit/playbook/languages.md` with CV and application conventions by country and language. The README is also in Spanish, French and German, and the scout skill points to national and regional job boards.
- Three new examples besides Maya: Lucía (Spanish, nurse), Claire (French, executive assistant) and Jonas (German, industrial mechanic).
- Publishing safety: before the first push of a session, Claude confirms the repository is private (`gh`, else an anonymous GitHub request, else the person's own check of the repository page). If it is public or unconfirmed, Claude commits and does not push, and explains the fix (`kit/playbook/privacy.md`). In a cloud or web session this is settled before the interview, because unpushed work is lost when the session ends. Claude also asks the person to merge a session branch at the end of a chat.
- Updater: `sh kit/update.sh [address]` now uses a list of the kit's own files (`kit/MANIFEST`). It replaces them, removes kit files the new version dropped, keeps files you added yourself, never touches `me/` or `jobs/`, refuses to run while kit files have unsaved changes, and stages the result for you to review and commit.
- CV builder: the PDF is named `<Name>_CV` unless cv.json sets `"output"` (the template no longer sets one); PDFs carry the real creation date; French typography; the `requirements.txt` pins a reportlab that works on Python 3.9 as well.
- Tracker: reads CSVs saved by spreadsheet apps with semicolons, keeps columns you add, and takes `--dir FOLDER` (or `LUCKY_BREAK_JOBS`) to use another folder.
- Non-software fields: guidance for licences and registrations, certifications, honest scope, career changers and returners (`kit/playbook/cv.md`, setup skill).
- Skills carry the core rules themselves, so they also work when installed as a plugin. `me/source/` is created for files the person shares.
- Tests for the scripts, and a CI check that runs them.

## 0.1.0

- First private version: onboarding interview, fact bank, tailored CVs with an ATS-friendly PDF builder and checker, tracker, scouting, interview prep, and a Claude Code plugin marketplace.
