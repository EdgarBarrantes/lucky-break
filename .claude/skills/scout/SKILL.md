---
name: scout
description: Find new job openings that match the person's lucky-break profile, check them against their constraints, and add the best to the prospects tracker with a short why and gaps. Use when they ask for openings, leads, "what should I apply to", or for a recurring job scout; can also be set up as a scheduled task.
---

# Scout: find the next applications

Paths are relative to the person's lucky-break repository. Read `me/profile.md` (targets, location, setup, pay, deal-breakers) and `me/lessons.md`, and list current prospects and applications so you don't add duplicates (`python3 kit/scripts/tracker.py prospect list --all` and `list --all`).

## Search
Run several targeted searches, one per target title and place, rather than one broad one. Good sources, by kind of work:
- Company careers pages and the job boards behind them: Ashby (jobs.ashbyhq.com), Greenhouse (boards.greenhouse.io), Lever (jobs.lever.co), Workable, Personio, Teamtailor, SmartRecruiters. Searching `site:jobs.ashbyhq.com "<title>" <location>` finds fresh postings.
- LinkedIn Jobs and Indeed (often need a browser tool), the national job boards of their country, and remote boards (We Work Remotely, Remote OK, Himalayas, Wellfound for startups).
- Field-specific boards and communities (for example: Hacker News "Who is hiring" for software, idealist for nonprofits, specialist boards for design, health, education or research).
- Contract work: vetted marketplaces suited to their field.
- Warm paths beat cold ones: former colleagues' companies, people who wrote them recommendations, alumni networks. Suggest one or two warm intros when you see them.

## Filter
Keep only roles that pass `me/profile.md` (right to work, setup, location, pay floor if listed, deal-breakers) and that are open now. Prefer postings from the last two weeks; good roles fill fast and early applicants get read first.

## Record
For each keeper: `python3 kit/scripts/tracker.py prospect add --company ... --role ... --link ... --priority 1|2|3 --location ... --pay ... --why "<one line>" --gaps "<one line>" --added-by "Claude (scout)"`. Mark closed postings `--status Closed` with `prospect set`.

## Report
A short list: the top 1 to 3 to apply to today with one line each, then the rest. End with a concrete suggestion ("Want me to prepare Tidewater first?").

## As a scheduled task
If they want a recurring scout and a scheduling tool is available, create one (for example weekday mornings) whose prompt says: open the lucky-break repo, run the `scout` skill, commit and push, and send a summary with a "Today: apply to" list. Mention that a cloud run can't reach their computer unless it's set up to.
