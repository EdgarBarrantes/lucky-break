# Changelog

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
