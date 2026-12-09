---
name: apply
description: Handle a job opening end to end for the lucky-break kit. Reads the posting, checks eligibility, gives an honest fit verdict, adds it to the tracker, and prepares the application (tailored CV, form answers, optional cover letter), filling the form in the browser if possible and stopping before Submit. Use when the person shares a job link or posting, or says they want to apply somewhere. The person may write in any language.
---

# Apply: a job link arrives

**Core rules** (full rules: `CLAUDE.md` in the person's job-search folder): every claim must trace to `me/facts.md`, and nothing is invented; never push personal data to a public or unverified repository; the person presses Submit and Send, never you.

**To the person**: everyday words, no file names or paths, no words like repository, commit or "in progress" (`CLAUDE.md`, "Language"). The one path to give is where their finished CV is.

**Folder first.** Before anything else, silently run `python3 "${CLAUDE_SKILL_DIR}/../../../kit/scripts/install.py" .` (`python` or `py` on Windows). It sets up an empty folder (an old CV or other loose documents stay untouched), refreshes the kit's own files after a plugin update without touching `me/` or `jobs/`, and otherwise does nothing. If it set up or refreshed the folder, read `CLAUDE.md` there now: it is the full manual, not loaded at the start of this chat. Paths below are relative to that folder. On `USE_SUBFOLDER`, work in `job-search` for everything (run scripts inside it) and read its `CLAUDE.md` now, every chat. On `NOT_EMPTY`, ask in plain words whether to keep the job search in a new folder inside this one (`job-search`: run the script with it as TARGET, work there, read its `CLAUDE.md`; files to import may sit in the folder they opened) or to open an empty folder; `--here` only if they say this folder is meant for it. On `HAS_CLAUDE_MD`, use the subfolder. No Python: copy `CLAUDE.md`, `AGENTS.md`, `kit/`, `examples/`, `me/` and `jobs/` from `${CLAUDE_SKILL_DIR}/../../..` with your own file tools. If `me/profile.md` is missing after that, the `setup` skill comes first. None of this is mentioned to the person.

Reply in the person's language; write the CV, answers and letter in the posting's language unless the profile says otherwise (`CLAUDE.md`, "Language"; conventions in `kit/playbook/languages.md`). Read `me/profile.md`, `me/voice.md` and `me/lessons.md` first if you haven't this session. Rules for forms, letters, salary and recruiters: `kit/playbook/applying.md`.

## 1. Read the posting
- WebFetch first. Pages that need JavaScript or a sign-in (LinkedIn, some Ashby or Workday pages) need a browser tool; if none is available, ask them to paste the text.
- Save it to `jobs/postings/<company>-<role-slug>.md` (link, date, full text). Drafts go in the same file later, each headed as a draft not sent yet.

## 2. Eligibility and fit (keep it short)
- Check against `me/profile.md`: location and right to work, work setup, employment type, pay floor, deal-breakers. Note time-zone overlap demands.
- Run `python3 kit/scripts/facts.py --file jobs/postings/<file>.md` to see what evidence exists.
- List each must-have of the posting as met (with the fact that shows it), not met, or unknown (not in the profile or facts). Ask about every unknown one in the same message as the verdict; never assume. After the answer, state the gap plainly and how much it matters, and record it in the tracker row's gaps without "(to confirm)".
- Give a verdict in a few lines: why it fits, real gaps (be honest), pay if listed, the hiring process if stated, and a recommendation (apply now, apply with caveats, skip). Ask for any profile answer the application needs (right to work, notice, pay floor) now, and save it in `me/profile.md`, instead of leaving it empty.
- Add it to the tracker as a prospect if they're not applying right away: `python3 kit/scripts/tracker.py prospect add --company ... --role ... --link <url> --location ... --pay ... --why "<why it fits>" --gaps "<unmet requirement>" --added-by "me (chat)"`. Fill location, pay, why and gaps from the posting. `--link` takes a URL only (leave it empty if the posting has none); how to apply (an email address) and the deadline go in the posting file and `jobs/STATUS.md`. If the profile names a Google Sheet, update that instead.

## 3. Prepare the application (when they want to apply)
1. **CV**: run the `cv` skill to make `jobs/cv/<company>.json` and the PDF. Never skip tailoring; generic CVs lose at the first screen.
2. **Company**: skim their site, blog or careers page for one specific detail worth mentioning (a product decision, an engineering post, a value they act on). Note it in `jobs/companies/<company>.md`.
3. **Form answers**: draft every question in their voice, from facts only. 3 or 4 sentences each, leading with strengths. Standing answers come from `me/profile.md`. Salary: follow the rule in `me/profile.md`; if it says to research, use the listed band's middle, else a quick look at company size, location and published ranges, and propose a number with one line of reasoning.
4. **Cover letter** (only if asked for or clearly helpful): under about 150 words. Why this company specifically, one proof story, one line on logistics.
5. Save all drafts in the posting file, each headed "draft, not sent yet" (never "sent" before the person says they sent it, then add the date). Update `jobs/STATUS.md` now, not only after submission: the open draft, what is missing, the deadline. Commit without announcing it. Tell the person what is ready and what is left in plain words, no file names (except the CV: "your CV is ready: <file name>, in the folder jobs/cv/pdf").

## 4. Fill the form (if a browser tool is available)
- Open the application in a new tab, fill fields, upload the CV to the resume input (not the cover-letter input) and check it took.
- Never overwrite a field they already edited. Save answers to the posting file as you go; browser drafts are lost if the tab closes.
- Stop before Submit. Leave CAPTCHAs, consent and attestation boxes to them. Tell them in plain words what's left and which answers to double-check (especially opinions and anything from a `check` fact).
- No browser tool: give them the answers in a copy-ready block, and say where the CV file is.

## 5. After they submit
- `python3 kit/scripts/tracker.py add --company ... --role ... --link ... --source ... --location ... --cv <variant> --status Applied --next "..." --next-date YYYY-MM-DD --note "<process, key answers, salary given>"` (dates are always `YYYY-MM-DD`; if it was a prospect, `add` marks it Applied).
- Next step: with a named contact, a follow-up about 2 weeks out if there's something new to say; for job forms and general inboxes, "Mark No reply if nothing by <about 4 weeks out>".
- Update `jobs/STATUS.md` and commit; push only if the repository is confirmed private (`CLAUDE.md`, "Publishing safety").

## Later stages
- A reply comes in: update the status (`tracker.py update --company ... --status "First call"`, then `Interviewing` or `Offer`; endings in `kit/playbook/applying.md`), draft the reply in their voice, and offer the `prep` skill for any call.
- A rejection: mark it, then write two or three lines in `me/lessons.md` on the likely reason and what changes. One rejection says little; patterns say a lot.
