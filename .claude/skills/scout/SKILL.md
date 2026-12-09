---
name: scout
description: Find new job openings that match the person's lucky-break profile, check them against their constraints, and add the best to the prospects tracker with a short why and gaps. Use when they ask for openings, leads or "what should I apply to", or for a recurring scout. Any language.
---

# Scout: find the next applications

**Core rules** (full rules: `CLAUDE.md` in the person's job-search folder): every claim must trace to `me/facts.md`, and nothing is invented; never push personal data to a public or unverified repository; the person presses Submit and Send, never you.

**To the person**: everyday words, no file names, paths or words like repository, commit or "in progress" (`CLAUDE.md`, "Language"). Short replies, no bold, no headings, at most 3 questions, each reminder once. The one path to give is where their finished CV is.

**Folder first.** Before anything else, silently run `python3 "${CLAUDE_SKILL_DIR}/../../../kit/scripts/install.py" .` (`python` or `py` on Windows). It sets up the folder (or `job-search` inside it when it has other files) and refreshes kit files after a plugin update, never touching `me/` or `jobs/`. If it set up or refreshed anything, read the `CLAUDE.md` there now: it is the full manual. On `USE_SUBFOLDER`, work in `job-search` for everything (run scripts inside it), read its `CLAUDE.md` now, every chat, and never ask the person about it. On `NOT_EMPTY` or `NOT_HERE`, tell the person in one plain sentence to make a new empty folder for their job search and open that in Claude. No Python: copy `CLAUDE.md`, `AGENTS.md`, `kit/`, `me/` and `jobs/` from `${CLAUDE_SKILL_DIR}/../../..` with your own file tools. If `me/profile.md` is missing after that, `setup` comes first. Never mention any of this.

Read `me/profile.md` (targets, location, setup, pay, deal-breakers) and `me/lessons.md`, and list current prospects and applications so you don't add duplicates (`python3 kit/scripts/tracker.py prospect list --all` and `list --all`).

## Search
No web search: say so as in `CLAUDE.md` ("Language") and ask them to paste links. Otherwise run several targeted searches, one per target title and place, rather than one broad one. Search in the language of the local market, with the local job titles (ask the person what the role is called there, and use the terms from their fact tags). Report to them in their own language. The sources below lean English and US; for their country and language, first find the national and regional boards: search for "<job title in local language> <city or country>" and for "job boards <country>", see which sites the results keep returning, and ask the person which ones their field really uses. A few well-known ones, as a starting point only (check they are still current):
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
A short list: the top 1 to 3 to apply to today with one line each, then the rest. End with a concrete suggestion ("Want me to prepare Tidewater first?"). After the first successful scout, make the regular-search offer below.

## A regular search
Offer it once ever, in one sentence in their language, right after the first successful scout (or at the end of setup, see `setup`): "Shall I look for new openings every Monday and Thursday morning and have a short list ready when you open Claude?" Write `offered: regular search (YYYY-MM-DD)` and their answer under Decisions. Skip it if that line exists, unless they ask for it.
- Only with a scheduling tool that runs on this computer and can open this folder (in the Claude desktop app, its scheduled tasks; tool names vary). If there is none, or only a cloud schedule that cannot see the folder, do not offer it; if they ask, say plainly that it needs the Claude desktop app's scheduled tasks. Never create a schedule without their yes.
- The task's prompt: open the folder at <the full path of the job-search folder>, run the `scout` skill, add at most 5 good openings to the list of openings, note which follow-ups are due, write a short "Today" note at the top of `jobs/STATUS.md`, send nothing, apply to nothing.
- When it is created, say once: they can stop it any time by asking ("stop the regular search").
