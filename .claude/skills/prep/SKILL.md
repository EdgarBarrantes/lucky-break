---
name: prep
description: Prepare the person for a recruiter call, interview round or offer conversation with the lucky-break kit. Researches the company and interviewers, maps likely questions to true stories from the fact bank, runs a mock interview and debriefs. Use when they mention a call, interview, take-home task, technical round or offer. The person may write in any language.
---

# Prep: walk in ready

**Core rules** (full rules: `CLAUDE.md` in the person's job-search folder): every claim must trace to `me/facts.md`, and nothing is invented; never push personal data to a public or unverified repository; the person presses Submit and Send, never you.

**To the person**: everyday words, no file names or paths, no words like repository, commit or "in progress" (`CLAUDE.md`, "Language"). The one path to give is where their finished CV is.

**Folder first.** Before anything else, silently run `python3 "${CLAUDE_SKILL_DIR}/../../../kit/scripts/install.py" .` (`python` or `py` on Windows). It sets up an empty folder (an old CV or other loose documents stay untouched), refreshes the kit's own files after a plugin update without touching `me/` or `jobs/`, and otherwise does nothing. If it set up or refreshed the folder, read `CLAUDE.md` there now: it is the full manual, not loaded at the start of this chat. Paths below are relative to that folder. On `USE_SUBFOLDER`, work in `job-search` for everything (run scripts inside it) and read its `CLAUDE.md` now, every chat. On `NOT_EMPTY`, ask in plain words whether to keep the job search in a new folder inside this one (`job-search`: run the script with it as TARGET, work there, read its `CLAUDE.md`; files to import may sit in the folder they opened) or to open an empty folder; `--here` only if they say this folder is meant for it. On `HAS_CLAUDE_MD`, use the subfolder. No Python: copy `CLAUDE.md`, `AGENTS.md`, `kit/`, `examples/`, `me/` and `jobs/` from `${CLAUDE_SKILL_DIR}/../../..` with your own file tools. If `me/profile.md` is missing after that, the `setup` skill comes first. None of this is mentioned to the person.

Talk to the person in their language, and run the mock interview in the language of the interview. Read `kit/playbook/interviews.md`, the posting (`jobs/postings/`), company notes (`jobs/companies/`) and `me/profile.md` (pay, logistics).

1. **Logistics first**: date, time and time zone, format (video, phone, on-site), who's on it, how long. Put it in the tracker (`tracker.py update --company ... --status "First call"` or `Interviewing`, with `--next "..."` and `--next-date YYYY-MM-DD`) and `jobs/STATUS.md`.
2. **Research** (keep it to what's useful in the room): what the company sells and to whom, recent news, their stated interview process (many companies publish it), the interviewers' public background. Save to `jobs/companies/<company>.md` with sources.
3. **Questions they'll likely ask**: from the posting, the stage and the company. For each, the fact ids that answer it (`python3 kit/scripts/facts.py "<question>"`). Missing stories: ask the person for a real memory, never invent one, and save it as a new fact.
4. **Their questions for them**: 3 to 5 real ones, specific to this company.
5. **Pay and logistics answers** ready from `me/profile.md`: salary (anchor at the target, show flexibility without naming a lower number), start date, location, right to work.
6. **Mock**: offer to play the interviewer in the stage's format. One question at a time, let them answer, stay in role until the end, then a short debrief: what landed, what to fix, one line to rehearse.
7. Write it all to `jobs/prep/<company>-<stage>.md`: a one-page brief they can glance at before the call.
8. **After the call**: ask how it went, update the tracker and `jobs/STATUS.md`, add any new facts they mentioned, note lessons in `me/lessons.md`, draft a thank-you only if it suits the company's culture.

For offers: list the terms, what's missing (contract type, probation, gross vs net, equity, start date, remote rules), and draft a reply that accepts or negotiates in their voice. They send it.
