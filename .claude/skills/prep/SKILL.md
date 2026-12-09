---
name: prep
description: Prepare the person for a recruiter call, interview round or offer conversation with the lucky-break kit. Researches the company and interviewers, maps likely questions to true stories from the fact bank, runs a mock interview and debriefs. Use when they mention a call, interview, take-home task, technical round or offer. The person may write in any language.
---

# Prep: walk in ready

**Core rules** (full rules: `CLAUDE.md` in the person's job-search folder): every claim must trace to `me/facts.md`, and nothing is invented; never push personal data to a public or unverified repository; the person presses Submit and Send, never you.

**To the person**: everyday words, no file names, paths or words like repository, commit or "in progress" (`CLAUDE.md`, "Language"). Short replies, no bold, no headings, at most 3 questions, each reminder once. The one path to give is where their finished CV is.

**Folder first.** Before anything else, silently run `python3 "${CLAUDE_SKILL_DIR}/../../../kit/scripts/install.py" .` (`python` or `py` on Windows). It sets up the folder (or `job-search` inside it when it has other files) and refreshes kit files after a plugin update, never touching `me/` or `jobs/`. If it set up or refreshed anything, read the `CLAUDE.md` there now: it is the full manual. On `USE_SUBFOLDER`, work in `job-search` for everything (run scripts inside it), read its `CLAUDE.md` now, every chat, and never ask the person about it. On `NOT_EMPTY` or `NOT_HERE`, tell the person in one plain sentence to make a new empty folder for their job search and open that in Claude. No Python: copy `CLAUDE.md`, `AGENTS.md`, `kit/`, `examples/`, `me/` and `jobs/` from `${CLAUDE_SKILL_DIR}/../../..` with your own file tools. If `me/profile.md` is missing after that, `setup` comes first. Never mention any of this.

Talk to the person in their language, and run the mock interview in the language of the interview. Read `kit/playbook/interviews.md`, the posting (`jobs/postings/`), company notes (`jobs/companies/`) and `me/profile.md` (pay, logistics).

1. **Logistics first**: date, time and time zone, format (video, phone, on-site), who's on it, how long. Put it in the tracker (`tracker.py update --company ... --status "First call"` or `Interviewing`, with `--next "..."` and `--next-date YYYY-MM-DD`) and `jobs/STATUS.md`.
2. **Research** (keep it to what's useful in the room): what the company sells and to whom, recent news, their stated interview process (many companies publish it), the interviewers' public background. Save to `jobs/companies/<company>.md` with sources.
3. **Questions they'll likely ask**: from the posting, the stage and the company. For each, the fact ids that answer it (`python3 kit/scripts/facts.py "<question>"`). Missing stories: ask the person for a real memory, never invent one, and save it as a new fact.
4. **Their questions for them**: 3 to 5 real ones, specific to this company.
5. **Pay and logistics answers** ready from `me/profile.md`: salary (anchor at the target, show flexibility without naming a lower number), start date, location, right to work.
6. **Mock**: offer to play the interviewer in the stage's format. One question at a time. After each answer give one or two lines of feedback, then the next question. At the end a short debrief: what landed, what to fix, one line to rehearse.
7. Write it all to `jobs/prep/<company>-<stage>.md`: a one-page brief they can glance at before the call.
8. **After the call**: ask how it went, update the tracker and `jobs/STATUS.md`, add any new facts they mentioned, note lessons in `me/lessons.md`, draft a thank-you only if it suits the company's culture.

For offers: list the terms, what's missing (contract type, probation, gross vs net, equity, start date, remote rules), and draft a reply that accepts or negotiates in their voice. They send it.
