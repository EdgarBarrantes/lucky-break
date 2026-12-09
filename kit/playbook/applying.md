# Applying: forms, letters, salary, recruiters, tracking

## Speed and volume
- Apply in a posting's first days. Good roles close within a week or two; screeners read the newest first.
- Keep volume up. One rejection at the CV stage says little. A pattern of them says the CV or the targeting needs work: write it in `me/lessons.md`.
- A same-day template rejection means the first screen cut it (keywords, location, or an AI ranking), not a deep comparison. Tighten the variant for the next one.

## Form answers
- 3 or 4 sentences. Lead with what they have. Only state a gap if asked directly.
- One specific detail about the company (a product decision, a post they wrote, how they work) beats any amount of enthusiasm.
- Never criticise a product close to theirs or a former employer.
- Match the register: terse postings and optional "anything else?" fields get about 100 words.
- AI screeners flag low-effort answers. Answer the question asked, with a real example.

## Cover letters
- Under about 150 words, three short paragraphs: why this company specifically; one true story showing the skill the role needs, with its outcome; logistics (availability, location, right to work) in a line.
- Don't restate the requirements with enthusiasm in front. No "great communicator" without proof. No formal flourishes for informal companies.
- Every claim must match the CV and LinkedIn.
- Save the letter or cover email also as plain text next to the CV: `jobs/cv/pdf/<Name>_Letter_<Company>.txt`, holding only the letter. The "draft, not sent yet" label goes in the reply and the posting notes, so it never gets pasted into the letter. Tell the person where it is as for the CV.

## Salary
- Use the rule in `me/profile.md`. Default: the middle of the listed band. No band: check company size and funding, where the team is based, published ranges (Levels.fyi, Glassdoor, government or union scales where they exist), then propose a number with one line of reasoning. Lower for small or low-paying companies, higher for well-funded ones.
- With recruiters, anchor high and signal flexibility without naming a lower number.
- Be clear whether a number is gross or net, and per year, month or hour. Contract rates should cover the employer costs and holidays they no longer pay.

## Recruiters (agencies)
- Two agencies on the same role: tell the second one you're already in touch through another, and don't send the CV. A double submission can get you dropped.
- Draft replies in their voice; they send them.
- Scams: unsolicited "recruiters" with vague startups, flattery that mirrors the CV's keywords, a "test project" repository or a meeting app to install. Never run their code or software. Check the real company domain (lookalikes such as `.org` for a `.com`), the person's history, and whether the job exists on the company's own site.

## Follow-ups
- Only when there's a named person (recruiter, hiring manager), about two weeks after the last contact, ideally with something new to say.
- Job forms and general inboxes get no follow-up. Mark them "No reply" after about four weeks.
- Avoid chasing during holiday weeks.

## Tracker statuses (exact values)
- Active: `Applied` (waiting) > `First call` (first conversation with a recruiter or hiring manager, booked or done) > `Interviewing` (any later round: technical, task, panel, founders) > `Offer`.
- Endings: `Accepted`, `Rejected at CV` (before any call), `Rejected after calls`, `No reply` (silent about four weeks), `Closed` (role filled or pulled before a decision), `Withdrawn` (they pulled out).
- Details of a stage (who, when, booked or done) go in `next_step`, `next_step_date` and `notes`, never in `status`.
- Prospects: `Open`, `Watch`, `Applied`, `Skipped`, `Closed`. `added_by` records who found it (`me (chat)`, `Claude (scout)`); it's history, not priority.

## The CSV files
The person can open `jobs/applications.csv` and `jobs/prospects.csv` in a spreadsheet app. Files saved with semicolons (Excel in many countries) work, and columns they add are kept. Keep the header row, save as CSV (UTF-8), and close the file in the app before a script changes it. `tracker.py --dir FOLDER` (or the environment variable `LUCKY_BREAK_JOBS`) uses another folder.

## Google Sheets instead of CSV (optional)
If `me/profile.md` says `Tracker: google-sheet <id>` and a Google Sheets connector is available, keep the same columns as the CSVs in two tabs (Applications, Prospects) and update the sheet instead. Find rows by company right before writing; never reuse row numbers from an earlier read.

## What the person always does themselves
Pressing Submit, CAPTCHAs, consent and attestation boxes, sending emails and messages, accepting offers, and editing public profiles (Claude may apply an edit only after they approve the exact text).
