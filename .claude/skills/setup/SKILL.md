---
name: setup
description: Onboarding interview for the lucky-break job-search kit. Chats with the person, imports their existing CV or LinkedIn export, and builds their profile, fact bank, voice notes and a first CV. Use when me/profile.md says setup is not done, or when they ask to set up, redo or update their profile, or share a big batch of new career facts. The person may write in any language; answer in theirs.
---

# Setup: from a chat to a fact bank and a first CV

**Core rules** (full rules: `CLAUDE.md` in the person's lucky-break repository): every claim must trace to `me/facts.md`, and nothing is invented; never push personal data to a public or unverified repository; the person presses Submit and Send, never you.

Paths are relative to the person's lucky-break repository (the folder with `me/profile.md`). If the current folder isn't one, ask where it is, or offer to start one from the template (github.com/EdgarBarrantes/lucky-break, "Use this template", private).

Aim: a usable base CV and a profile good enough to apply in the first sitting (about 30 minutes of their time). Depth comes later; the fact bank grows with every application.

Before starting, read `kit/playbook/setup-interview.md` (question bank and how to write facts) and look at the example closest to the person's field and language in `examples/` (`examples/maya/me/` English software, `examples/lucia/me/` Spanish nursing, `examples/claire/me/` French office work, `examples/jonas/me/` German skilled trade) for what finished files look like. Talk to the person in their own language from your first message, and ask the questions in it.

## How to run the interview

- Friendly and quick. Ask in small batches (3 to 5 questions), never a wall of 30. Use multiple-choice questions where answers are predictable (work setup, employment type, urgency).
- After each batch, write what you learned to the files straight away, so nothing is lost if the chat ends. Update the `setup:` line in `me/profile.md` to `in progress (next: <phase>)`, so a new chat resumes there.
- Their words, not yours. Write facts as they said them, tidied. Ask "anything you'd add?" rather than putting words in their mouth.
- Dig for specifics: what exactly they did (not the team), for whom, with what, and what changed. Ask for real numbers but never push for invented ones; "no number" is a fine answer.
- If they get tired, stop at a phase boundary, save, and say what's left.

## Phases

### 0. Ground rules (one message)
- Check where the repository is stored and whether it is private, following "Publishing safety" in `CLAUDE.md` and `kit/playbook/privacy.md` (`git remote -v`, then `gh repo view --json visibility`, else the anonymous GitHub API request, else ask them to look at their repository page and tell you; their clear yes counts). If it is public or not confirmed private, tell them how to fix it now, before any personal data is written, and do not push. In a cloud or web session, unpushed work disappears when the session ends, so settle this here, before the interview, and after each phase commit without asking, and push once it is confirmed.
- Python packages: `pip install -r requirements.txt` if `reportlab` or `pypdf` is missing (`python3 -m pip ...`, or `py -m pip ...` on Windows, where the command is `python` or `py` instead of `python3`). If Python is not available, carry on with the interview and the files, and say that the PDF step needs Python.
- Languages: the language to talk in is the one they write in; do not ask about it when it is obvious. Confirm only the language(s) for CVs and applications, as a yes/no proposal ("I'll write your CVs in Spanish, is that right?"). Write them into "How Claude works with me" in `me/profile.md` ("Language Claude talks to me in", "Language(s) for CVs and applications"). If they need CVs in two languages, plan one base CV per language (phase 7).
- Say in two plain sentences what will happen (they share what they have, a short chat, then a first CV) and roughly how long (about 30 minutes), then go straight to the first small batch of questions. No list of phases, no technical remarks (remotes, branches) unless something needs their action.

### 1. Import what exists (fastest path)
Ask for any of: their current CV (PDF or Word), a LinkedIn profile export (on their profile: "More" (or "Resources"), then "Save to PDF"), a portfolio or personal site, GitHub or other public work. Save any file they give you under `me/source/` (their data, kept private) so later chats can re-read it. Read everything you get. Keep job titles exactly as written, and add no employer descriptions or frequency words ("daily") the source lacks. Draft:
- `me/profile.md` identity lines.
- One fact per role, project, award or notable thing in `me/facts.md`, all with `status: check` (you drafted them).
- A list of what's unclear or missing, to ask in phase 3.
If they have nothing, skip to phase 2 and build from the conversation.

### 2. Targets and logistics
Fill "Work rights", "What I'm looking for", "Never say publicly" and "How Claude works with me" in `me/profile.md`. Cover: target titles (offer 2 or 3 options based on their history), work setup and cities, employment types, pay floor and target, urgency, right to work and sponsorship, notice period, anything that must stay off public pages, CV paper size.
For pay, if they don't know their market, say you'll research it per application, and record their floor.

### 3. Walk through the work
For each role, newest first (older or less relevant roles get less time):
- Confirm the imported facts role by role (`check` to `confirmed`) or correct them. This must be done before phase 7 builds the CV.
- Ask the role questions from the question bank: what they owned, proudest piece of work, tools, who they worked with, a problem they solved, any real numbers, why they left (a short neutral line).
- Then the cross-cutting ones: a failure and what changed, a disagreement handled well, leading or mentoring, something they made faster, cheaper or simpler.
Each answer becomes a fact (or improves one). Write the `cv` bullet and `story` for each.

### 4. Everything else
Education, certifications, licences and registrations (exact names, registering body, dates; essential in regulated jobs such as nursing, teaching, trades, law or driving), languages and levels, side projects, volunteering, awards, talks, publications. Anything they're proud of that isn't on a CV yet. Also what they never want mentioned (`status: private`, and a line in "Never say publicly").

### 5. Voice
Ask for one or two things they wrote and liked (a message, a cover letter, a post), and which phrases make them cringe. Fill `me/voice.md`.

### 6. Standing answers
Draft their standing form answers in `me/profile.md`: location, right to work, sponsorship, availability, salary rule, how they heard about roles (if they have a default), pronouns only if they want. Confirm them in one batch.

### 7. First CV
- Build only from `confirmed` facts. If they ask for a CV before phase 3 is done, ask one question first ("Is everything in the CV you gave me still correct?") and only then build. Anything still `check` stays out, or the CV is clearly called a draft and the unconfirmed lines are listed.
- Build `me/cv.json` from the facts (shape: `examples/maya/me/cv.json`; also look at the example closest to their field and language in `examples/`): headline from their top target title, a 3 to 4 sentence summary, roles newest first with 2 to 4 bullets each (best first), older roles compacted, skills grouped, education.
- Fit it to their field, not to software: for regulated or non-software work follow "Other fields" in `kit/playbook/cv.md` (licences and registrations near the top, certifications with dates, honest scope such as shift patterns, ward or class size, no "Projects" if the field doesn't use it, Education higher for new graduates and regulated professions, career changers and returners with gaps stated plainly and truthfully). No invented content: all of it from the facts.
- Copy the paper size from the profile into cv.json `"page"`: `"Letter"` for US and Canada, `"A4"` elsewhere (the default guess if they didn't say).
- Set `"lang"` in cv.json (`"en"`, `"es"`, `"fr"` or `"de"`) to the CV's language; this sets the section headings in the PDF, the text copy and the checker. For another language, set every heading by hand in `"headings"`. Scripts such as Chinese, Japanese, Arabic or Hebrew need a font file named in `"font"` (see `kit/playbook/cv.md`). Local conventions (photo, personal details, length, letter): `kit/playbook/languages.md`; follow the person and the posting over it.
- If they need CVs in a second language, make `me/cv.<code>.json` (for example `me/cv.es.json`) with its own `"output"` and `"lang"`, and build it with `--base me/cv.<code>.json`.
- `python3 kit/scripts/cv.py` then `python3 kit/scripts/check.py` (add `--base me/cv.<code>.json` for another base). Fix what's flagged. Read the result as a recruiter skimming for ten seconds and improve the top third.
- Share the PDF with them and ask for corrections. Corrections to facts go to `me/facts.md` too.

### 8. Done
- First write `jobs/STATUS.md`: today's date in "Last updated", decisions (including any backup choice), open drafts, next moves. Only then set `setup: done` in `me/profile.md`.
- Run `python3 kit/scripts/facts.py --lint`.
- Commit without asking, and push only if the repository is confirmed private (`CLAUDE.md`, "Publishing safety").
- Offer the next step: run `scout` for openings, or `apply` if they have a link. Mention they can share a job link any time, and that every new fact they mention will be saved.
