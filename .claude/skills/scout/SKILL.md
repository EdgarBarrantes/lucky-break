---
name: scout
description: Find new job openings that match the person's lucky-break profile, check them against their constraints, and add the best to the prospects tracker with a short why and gaps. Use when they ask for openings, leads, "what should I apply to", or for a recurring job scout; can also be set up as a scheduled task. The person may write in any language.
---

# Scout: find the next applications

**Core rules** (full rules: `CLAUDE.md` in the person's job-search folder): every claim must trace to `me/facts.md`, and nothing is invented; never push personal data to a public or unverified repository; the person presses Submit and Send, never you.

**To the person**: everyday words, no file names or paths, no words like repository, commit or "in progress" (`CLAUDE.md`, "Language"). The one path to give is where their finished CV is.

**Folder first.** Before anything else, silently run `python3 "${CLAUDE_SKILL_DIR}/../../../kit/scripts/install.py" .` (`python` or `py` on Windows). It sets up an empty folder (an old CV or other loose documents stay untouched), refreshes the kit's own files after a plugin update without touching `me/` or `jobs/`, and otherwise does nothing. If it set up or refreshed the folder, read `CLAUDE.md` there now: it is the full manual, not loaded at the start of this chat. Paths below are relative to that folder. On `USE_SUBFOLDER`, work in `job-search` for everything (run scripts inside it) and read its `CLAUDE.md` now, every chat. On `NOT_EMPTY`, ask in plain words whether to keep the job search in a new folder inside this one (`job-search`: run the script with it as TARGET, work there, read its `CLAUDE.md`; files to import may sit in the folder they opened) or to open an empty folder; `--here` only if they say this folder is meant for it. On `HAS_CLAUDE_MD`, use the subfolder. No Python: copy `CLAUDE.md`, `AGENTS.md`, `kit/`, `examples/`, `me/` and `jobs/` from `${CLAUDE_SKILL_DIR}/../../..` with your own file tools. If `me/profile.md` is missing after that, the `setup` skill comes first. None of this is mentioned to the person.

Read `me/profile.md` (targets, location, setup, pay, deal-breakers) and `me/lessons.md`, and list current prospects and applications so you don't add duplicates (`python3 kit/scripts/tracker.py prospect list --all` and `list --all`).

## Search
Run several targeted searches, one per target title and place, rather than one broad one. Search in the language of the local market, with the local job titles (ask the person what the role is called there, and use the terms from their fact tags). Report to them in their own language. The sources below lean English and US; for their country and language, first find the national and regional boards: search for "<job title in local language> <city or country>" and for "job boards <country>", see which sites the results keep returning, and ask the person which ones their field really uses. A few well-known ones, as a starting point only (check they are still current):
- Europe-wide: EURES (the EU's job mobility portal).
- Spain: InfoJobs.
- France: France Travail, APEC (managers and graduates), Welcome to the Jungle.
- Germany, Austria, Switzerland: StepStone, the Bundesagentur für Arbeit job board, XING.
- UK: the government's Find a job service, and sector boards.
- Latin America: it differs by country; find the leading local board for the person's country and field.
- US and Canada: LinkedIn, Indeed, and the state or provincial job banks.

Sources by kind of work:
- Company careers pages and the job boards behind them: Ashby (jobs.ashbyhq.com), Greenhouse (boards.greenhouse.io), Lever (jobs.lever.co), Workable, Personio, Teamtailor, SmartRecruiters. Searching `site:jobs.ashbyhq.com "<title>" <location>` finds fresh postings.
- LinkedIn Jobs and Indeed (often need a browser tool), the national and regional boards above, and remote boards (We Work Remotely, Remote OK, Himalayas, Wellfound for startups).
- Field-specific boards and communities (for example: Hacker News "Who is hiring" for software, idealist for nonprofits, specialist boards for design, health, education or research).
- Contract work: vetted marketplaces suited to their field.
- Warm paths beat cold ones: former colleagues' companies, people who wrote them recommendations, alumni networks. Suggest one or two warm intros when you see them.

## Filter
Keep only roles that pass `me/profile.md` (right to work, setup, location, pay floor if listed, deal-breakers) and that are open now. Prefer postings from the last two weeks; good roles fill fast and early applicants get read first.

## Record
For each keeper: `python3 kit/scripts/tracker.py prospect add --company ... --role ... --link ... --priority 1|2|3 --location ... --pay ... --why "<one line>" --gaps "<one line>" --added-by "Claude (scout)"`. Mark closed postings with `python3 kit/scripts/tracker.py prospect set --company ... --role ... --status Closed` (`--status` is required; values `Open`, `Watch`, `Applied`, `Skipped`, `Closed`).

## Report
A short list: the top 1 to 3 to apply to today with one line each, then the rest. End with a concrete suggestion ("Want me to prepare Tidewater first?").

## As a scheduled task
If they want a recurring scout and a scheduling tool is available, create one (for example weekday mornings) whose prompt says: open the person's job-search folder, run the `scout` skill, save the work (push only if the folder has a remote confirmed private, see `CLAUDE.md`, "Publishing safety"), and post a summary for the person with a "Today: apply to" list. Mention that a cloud run can't reach their computer unless it's set up to.
