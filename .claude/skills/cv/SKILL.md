---
name: cv
description: Build or tailor a CV with the lucky-break kit. Pulls true evidence from the fact bank, writes a per-application variant, renders a one-page ATS-friendly PDF and checks it against the posting's keywords and screening criteria. Use when the person asks for a CV or resume (in any language), a tailored version for a role, or changes to their base CV.
---

# CV: tailored, true, one page

**Core rules** (full rules: `CLAUDE.md` in the person's job-search folder): every claim must trace to `me/facts.md`, and nothing is invented; never push personal data to a public or unverified repository; the person presses Submit and Send, never you.

**To the person**: everyday words, no file names or paths, no words like repository, commit or "in progress" (`CLAUDE.md`, "Language"). The one path to give is where their finished CV is.

**Folder first.** Before anything else, silently run `python3 "${CLAUDE_SKILL_DIR}/../../../kit/scripts/install.py" .` (`python` or `py` on Windows). It sets up an empty folder (an old CV or other loose documents stay untouched), refreshes the kit's own files after a plugin update without touching `me/` or `jobs/`, and otherwise does nothing. If it set up or refreshed the folder, read `CLAUDE.md` there now: it is the full manual, not loaded at the start of this chat. Paths below are relative to that folder. On `USE_SUBFOLDER`, work in `job-search` for everything (run scripts inside it) and read its `CLAUDE.md` now, every chat. On `NOT_EMPTY`, ask in plain words whether to keep the job search in a new folder inside this one (`job-search`: run the script with it as TARGET, work there, read its `CLAUDE.md`; files to import may sit in the folder they opened) or to open an empty folder; `--here` only if they say this folder is meant for it. On `HAS_CLAUDE_MD`, use the subfolder. No Python: copy `CLAUDE.md`, `AGENTS.md`, `kit/`, `examples/`, `me/` and `jobs/` from `${CLAUDE_SKILL_DIR}/../../..` with your own file tools. If `me/profile.md` is missing after that, the `setup` skill comes first. None of this is mentioned to the person.

Read `kit/playbook/cv.md` first (how CVs are screened, the rules, other fields, languages and headings, the self-review checklist). Reply in the person's language; write the CV in the posting's language unless the profile says otherwise. Country conventions: `kit/playbook/languages.md`.

The CV's language is set by `"lang"` in cv.json (`en`, `es`, `fr`, `de`); `"headings"` overrides single headings, and is how other languages are set by hand. If the person has a base per language (`me/cv.es.json`), pick the base that matches the posting and pass it with `--base` to both `cv.py` and `check.py`.

## Base CV (no specific job)
Edit `me/cv.json` (or the base for the language they want), then `python3 kit/scripts/cv.py` and `python3 kit/scripts/check.py`. Fit the content to their field: `kit/playbook/cv.md`, "Other fields". Every change to a claim must also be true in `me/facts.md`.

## Tailored CV (one per application)
1. Save the posting text if it isn't saved (`jobs/postings/<file>.md`) and pull evidence: `python3 kit/scripts/facts.py --file jobs/postings/<file>.md -k 15`.
2. Create `jobs/cv/<company>.json` with only the overrides (see `examples/maya/jobs/cv/tidewater.json`, or the variant closest to their field and language: `examples/lucia/jobs/cv/torrealta.json` (Spanish, nursing), `examples/claire/jobs/cv/helianthe.json` (French, executive assistant), `examples/jonas/jobs/cv/falkenau.json` (German, industrial maintenance)):
   - `output`: `<Name>_CV_<Company>`.
   - `headline`: only a title the person has actually held, or a plain description of what they do. The posting's title goes in only if they held it; otherwise it may appear only as a marked aim where the local convention has one (French "Objectif : ...", or a summary sentence "seeking a store manager role"), never as their title. Never coin a title.
   - `summary`: the posting's must-haves in its own words, where true, plus the strongest proof. Same title rule as the headline.
   - `experience.items.<role>.bullets`: lead each role with its most relevant bullet; reword with the posting's terms; drop noise. Use `library` and `use` to pick from a role's stock bullets.
   - `experience.order`, `experience.compact`, `projects.order`, `skills`: reorder for this role.
   - `keywords`: the posting's must-have terms (tools, skills, domain words).
   - `criteria`: the requirements as a screener would phrase them, each with CV phrases that evidence it (`{"criterion": "...", "evidence": ["phrase in CV", ...]}`).
3. `python3 kit/scripts/cv.py jobs/cv/<company>.json` then `python3 kit/scripts/check.py jobs/cv/<company>.json`.
4. Fix everything flagged. A missing keyword or criterion is either missing evidence (search the facts again, or ask the person, then add a true fact and bullet) or a real gap (leave it out of the CV; address it in the form only if asked).
5. Be the critic before showing it: read the PDF as a recruiter skimming for ten seconds and as an AI screener checking each criterion. Look at the rendered page, not just the check output. Fix what's weak.
6. Tell them "your CV is ready: <file name>, in the folder jobs/cv/pdf" (attach or show it if you can). Commit; push only if the repository is confirmed private (`CLAUDE.md`, "Publishing safety").

## Never
- Add a skill, tool, number or duty that isn't in the facts. Take them from the `fact`, `cv`, `numbers` and `story` lines, never from `tags`: tags are search terms and may be broader than the truth.
- Use a `check` fact without a yes, name a `private` one, or put a title in the headline or summary that they never held.
- Let the CV disagree with LinkedIn or their site.
- Shrink fonts or margins to cram; cut words instead.
