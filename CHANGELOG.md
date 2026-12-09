# Changelog

## Unreleased (0.2.0)

- Languages: Claude talks to the person in their language; CVs and applications in the posting's language; one base CV per language (`--base`); `"lang"` in cv.json sets CV headings in English, Spanish, French and German, and `"headings"` sets any other language by hand. New playbook `kit/playbook/languages.md` with CV and application conventions by country and language. Two new language lines in `me/profile.md`. The scout skill now points to national and regional job boards.
- Safety: before the first push of a session, Claude checks that the repository is private and, if it is public or not confirmed private, commits locally only and explains how to fix it.
- Non-software fields: guidance for licences and registrations, certifications, honest scope, career changers and returners (`kit/playbook/cv.md`, setup skill).
- README rewritten for people who have never used GitHub, with Spanish, French and German translations.
- Setup: Python package install hints for more systems, files the person shares are saved in `me/source/`, the CV paper size is copied into cv.json `"page"`.
- Fixes to the CV builder, the tracker (`update` accepts `--cv`, `--location` and `--source`; `prospect set` requires `--status`; dates are `YYYY-MM-DD`) and the updater (`kit/update.sh` takes an optional address or path and refuses to run with uncommitted kit changes).
- Tests for the scripts.

## 0.1.0

- First private version: onboarding interview, fact bank, tailored CVs with an ATS-friendly PDF builder and checker, tracker, scouting, interview prep, and a Claude Code plugin marketplace.
