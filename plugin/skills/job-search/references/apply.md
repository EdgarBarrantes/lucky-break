# Apply: a job posting arrives

In chat mode (`portable-file`) the posting files, the two lists and `jobs/STATUS.txt` are sections of `my-job-search.txt`: the lists are its two csv blocks, a draft in progress is a line under Open drafts, and you hand the file over at the end. Reply in the person's language; write the CV, answers and letter in the posting's language unless the profile says otherwise (`languages`). Read `me/profile.txt`, `me/voice.txt` and `me/lessons.txt` first if you have not this chat.

## 1. Read the posting
- Read the web page first. Pages that need a sign-in or scripts (LinkedIn, some Workday or Ashby pages) may come back empty: then ask them to paste the text.
- Folder mode: save it as a file in `jobs/postings/` named after the company and the role, in lower case with hyphens, ending in txt (for example `tidewater-data-platform.txt`), holding the posting's link as the person gave it, the date if you know it, and the full text; drafts go in the same file later, each headed "draft, not sent yet". Chat mode: the posting's key lines go into the Openings or Applications notes, and a draft in progress is a line under Open drafts.

## 2. Eligibility and fit (keep it short)
- Check against `me/profile.txt`: location and right to work, work setup, employment type, pay floor, deal-breakers, time-zone demands.
- Read `me/facts.txt` and find the evidence for each must-have of the posting. List each as met (with the fact that shows it), not met, or unknown. Ask about every unknown in the same message as the verdict; never assume. After the answer, state the gap plainly and how much it matters, and rewrite the row's `why` and `gaps` cells in `jobs/prospects.csv` (and `notes` in `jobs/applications.csv`) so they say it plainly, without "(to confirm)".
- Give a verdict in two or three plain sentences, no list, no bold: why it fits, real gaps (be honest), pay if listed, and a recommendation (apply now, apply with caveats, skip). Example: "This looks like a good fit: you have managed the agendas and the seminar they ask for. The one gap is Spanish at B1, and the posting says it is a plus. I would apply now." Ask for any profile answer the application needs (notice, pay floor) now, and save it in `me/profile.txt`. Do not ask an EU citizen working in an EU country about a work permit; ask about right to work only when the facts leave it open.
- If they are not applying right away, add a row to `jobs/prospects.csv` and say "saved to your list of openings", never "added to your applications". Fill location, pay, why and gaps from the posting. The `link` column takes the posting's own page only (empty if none); the contact to apply to and the deadline go in the posting file and `jobs/STATUS.txt`.

## 3. Prepare the application (when they want to apply)
1. **CV**: make a tailored CV (`cv`). Never skip tailoring; generic CVs lose at the first screen.
2. **Company**: look at their site, blog or careers page for one specific detail worth mentioning (a product decision, a post, a value they act on). Note it at the top of the posting file.
3. **Form answers**: draft every question in their voice, from facts only. 3 or 4 sentences each, leading with strengths. Standing answers come from `me/profile.txt`. Salary: follow the rule in `me/profile.txt`; if it says to look it up, use the middle of the listed band, else a look at company size, location and published ranges, and propose a number with one line of reasoning.
4. **Cover letter** (only if asked for or clearly helpful): `letters`.
5. Save all drafts in the posting file, each headed "draft, not sent yet" (never "sent" before they say so). Update `jobs/STATUS.txt` now: the open draft, what is missing, the deadline. Tell them once what is ready, what is left and which answers to double-check (opinions, anything from a `check` fact), in two or three plain sentences with no list and no bold; with the first draft of the chat, say that you send nothing. Example: "Your CV for Tidewater and the three form answers are saved. Please check the answer about leaving your last job, it is in your words. I send nothing: you press Submit."

## 4. Fill the form (only if a browser tool is available)
Where you have a browser tool you can fill in the form up to the Submit button; otherwise you give the answers ready to paste. Open the application in a new tab, fill fields, put the CV in the resume input (the person saves the PDF first, so ask them for it) and check it took. Never overwrite a field they already edited. Save answers to the posting file as you go. Stop before Submit; CAPTCHAs, consent and attestation boxes are theirs. With no browser tool, give the answers in a copy-ready block and say where the CV is.

## 5. After they send it
Only when they say they sent it, dated the day they say ("yesterday" is yesterday). Add a row to `jobs/applications.csv` (or, if the company is already a row in `jobs/prospects.csv`, set that row's status to `Applied` and add the application row). Next step: with a named contact, a follow-up about 2 weeks out if there is something new to say; for job forms and general inboxes, "Mark No reply if nothing by <date about 4 weeks out>". Update `jobs/STATUS.txt`.

## Later stages
- A reply comes in: update the row's status, draft the reply in their voice, and offer interview prep for any call (`interview-prep`).
- A rejection: mark it, then write two or three lines in `me/lessons.txt` on the likely reason and what changes. One rejection says little; patterns say a lot.

## Speed and volume
Apply in a posting's first days; good roles close within a week or two. Keep volume up. A same-day template rejection means the first screen cut it (keywords, location, ranking): tighten the next CV.

## Form answers
- 3 or 4 sentences. Lead with what they have. State a gap only if asked directly.
- One specific detail about the company beats any amount of enthusiasm. Never criticise a former employer or a product close to theirs.
- Match the register: terse postings and optional "anything else?" fields get about 100 words.
- Answer the question asked, with a real example. Low-effort answers get flagged.

## Salary
- Default: the rule in `me/profile.txt`. With no band: company size and funding, where the team is based, published ranges (government or union scales where they exist), then a number with one line of reasoning.
- With recruiters, anchor at the target and signal flexibility without naming a lower number.
- Say whether a number is gross or net, per year, month or hour. Contract rates must cover costs and holidays the employer no longer pays.

## Recruiters and scams
- Two agencies on the same role: tell the second you are already in touch through another, and send no CV there.
- Draft replies in their voice; they send them.
- Scams: unsolicited "recruiters" with vague startups, flattery that mirrors the CV's keywords, a "test project" or a meeting app they ask you to use. Decline their code and software. Check that the sender's company is the real one (lookalike names with a different ending), the person's history, and whether the job is on the company's own site.

## Follow-ups
Only with a named person, about two weeks after the last contact, ideally with something new to say. Job forms and general inboxes get none: mark them No reply after about four weeks. Avoid holiday weeks.

## The two lists

`jobs/applications.csv` columns, in this order: `date_applied,company,role,link,source,contact,location,comp_asked,cv_used,status,last_update,next_step,next_step_date,notes`.

`jobs/prospects.csv` columns: `added,priority,company,role,link,location,pay,why,gaps,status,added_by`.

- Never remove or reorder the header row or columns; add rows at the end; keep a row's other cells when changing one. Dates are always `YYYY-MM-DD`. Put a cell in double quotes when it holds a comma or a quote (double the quote inside). One company and role is one row: look before adding, to avoid duplicates. Read the whole file right before you edit it.
- If the person saved a file with semicolons (Excel in many countries), keep their separator and their columns, including ones they added.
- Application statuses, exact values: `Applied` (waiting), `First call` (first conversation with a recruiter or hiring manager, booked or done), `Interviewing` (any later round), `Offer`. Endings: `Accepted`, `Rejected at CV`, `Rejected after calls`, `No reply`, `Closed` (role filled or pulled), `Withdrawn`. Details of a stage go in `next_step`, `next_step_date` and `notes`, never in `status`.
- Prospect statuses: `Open`, `Watch`, `Applied`, `Skipped`, `Closed`. `added_by` records who found it (`me (chat)`, `Claude (find jobs)`); `priority` is 1, 2 or 3.
- `cv_used` is the CV file's name. `last_update` is the date of the change, when you know it.
- If `me/profile.txt` names a Google Sheet as the tracker and a Sheets connector is available, keep the same columns in two tabs and update that instead.

## What the person always does themselves
Pressing Submit, CAPTCHAs, consent and attestation boxes, sending emails and messages, accepting offers, and editing public profiles (you may apply an edit only after they approve the exact text).
