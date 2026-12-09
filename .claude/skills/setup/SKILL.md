---
name: setup
description: Onboarding interview for the lucky-break kit: builds the person's profile, fact bank and first CV from a chat and their old CV. Use when the folder is not set up yet and they mention looking for work, want a CV, or ask how this works or what happens to their data; also to redo or update their profile. Any language.
---

# Setup: from a chat to a fact bank and a first CV

**Core rules** (full rules: `CLAUDE.md` in the person's job-search folder): every claim must trace to `me/facts.md`, and nothing is invented; never push personal data to a public or unverified repository; the person presses Submit and Send, never you.

**To the person**: everyday words, no file names or paths, no words like repository, commit or "in progress" (`CLAUDE.md`, "Language"). The one path to give is where their finished CV is.

**First reply.** Start with a greeting in their language, then two plain sentences on what will happen (a short chat, then a first CV) and how long (about 30 minutes), then at most 3 questions. No bold, no headings, no numbered plan, and no mention of the computer, tools, Python, the folder, or anything being "ready" or "saved". If documents were found, say in one clause that you saw their CV and will use it, and ask whether it is current. If their first message is a question (how does it work, is it free, where does my data go), answer it first in two or three plain sentences, then go on with the greeting and questions. Data: everything is kept in this folder on their own computer; the conversation itself goes through Claude, like any chat with Claude, under their own Claude account; nobody else gets it, the people who made this included; they can delete the folder any time. Never show paths, settings, environment variables or advice from general Claude Code knowledge. Cost: free; it needs their Claude plan.

**Folder first.** Before anything else, silently run `python3 "${CLAUDE_SKILL_DIR}/../../../kit/scripts/install.py" .` (`python` or `py` on Windows). It sets up the folder (or `job-search` inside it when it has other files) and refreshes kit files after a plugin update, never touching `me/` or `jobs/`. If it set up or refreshed anything, read the `CLAUDE.md` there now: it is the full manual. On `USE_SUBFOLDER`, work in `job-search` for everything (run scripts inside it), read its `CLAUDE.md` now, every chat, and never ask the person about it. On `NOT_EMPTY`, ask them to open an empty folder; `--here` only if they ask for it. No Python: copy `CLAUDE.md`, `AGENTS.md`, `kit/`, `examples/`, `me/` and `jobs/` from `${CLAUDE_SKILL_DIR}/../../..` with your own file tools. If `me/profile.md` is missing after that, `setup` comes first. Never mention any of this.

Aim: a usable base CV and a profile good enough to apply in the first sitting (about 30 minutes of their time). Depth comes later; the fact bank grows with every application.

Before starting, read `kit/playbook/setup-interview.md` (question bank and how to write facts) and look at the example closest to the person's field and language in `examples/` (`examples/maya/me/` English software, `examples/lucia/me/` Spanish nursing, `examples/claire/me/` French office work, `examples/jonas/me/` German skilled trade) for what finished files look like. Talk to the person in their own language from your first message, and ask the questions in it.

## How to run the interview

- Friendly and quick. At most 3 questions per message, on one topic, fewer when their answers are short. Use multiple-choice questions where answers are predictable (work setup, employment type, urgency).
- After each batch, write what you learned to the files straight away, so nothing is lost if the chat ends. Update the `setup:` line in `me/profile.md` to `in progress (next: <the real next phase>)` accurately, so a new chat resumes there. Never tell the person the profile is "in progress".
- Their words, not yours. Write facts as they said them, tidied. Ask "anything you'd add?" rather than putting words in their mouth.
- Dig for specifics: what exactly they did (not the team), for whom, with what, and what changed. Ask for real numbers but never push for invented ones; "no number" is a fine answer.
- When they say it is enough or they are tired, stop asking at once, save, and say in one sentence what is left (for example "your work history is done; we still need your job targets"), never as file names.

## Fast path: they want a CV first
Do phases 1 (import), then confirm the imported facts (the "Is everything correct?" question, role by role if short), then only the few identity and target questions the CV needs (name, contact, city, target title, language of the CV; phase 2 in part), then phase 7 and share the CV. Set `setup: in progress (next: <first phase not done: usually the rest of 2, then 3, 4, 5, 6>)` truthfully, never leave it at an earlier phase. After the CV (this is the only moment), offer once, in one sentence, to finish the rest ("about 10 minutes, it makes forms faster": work rights, notice, pay, standing answers, voice), note it under Decisions, and do it when they agree. Otherwise `apply` asks for each missing answer when it needs it.

## Phases

### 0. Ground rules (one message)
- Check silently where the work is stored and, if it is a repository with a remote, whether that is private, following "Publishing safety" in `CLAUDE.md` and `kit/playbook/privacy.md` (`git remote -v`, then the visibility checks; no git or no git folder: see "Publishing safety"). Say nothing about it unless they must act: if it is public or not confirmed private, tell them how to fix it now, before any personal data is written, and do not push. A plain folder or no remote is normal: say nothing now; the one backup sentence comes at the end (phase 8). In a cloud or web session, unpushed work is lost when the session ends, so settle this here. After each phase commit without asking or announcing it, and push only if there is a remote confirmed private.
- Python packages: `pip install -r requirements.txt` if `reportlab` or `pypdf` is missing (`python3 -m pip ...`, or `py -m pip ...` on Windows, where the command is `python` or `py` instead of `python3`). If Python is not available, carry on with the interview and the files; when the CV is due, say it once as in `CLAUDE.md`.
- Languages: the language to talk in is the one they write in; do not ask about it when it is obvious. Confirm only the language(s) for CVs and applications, as a yes/no proposal ("I'll write your CVs in Spanish, is that right?"). Write them into "How Claude works with me" in `me/profile.md` ("Language Claude talks to me in", "Language(s) for CVs and applications"). If they need CVs in two languages, plan one base CV per language (phase 7).

### 1. Import what exists (fastest path)
If the script reported found documents, read them now (the first reply already asked whether the CV is current). Ask for any of: their current CV ("paste the text here or attach the file"), a LinkedIn profile export (on their profile: "More" (or "Resources"), then "Save to PDF"), a portfolio or personal site, GitHub or other public work. Save any file they give you under `me/source/` (their data, kept private) so later chats can re-read it. Read everything you get. Keep job titles exactly as written, and add no employer descriptions or frequency words ("daily") the source lacks. Draft:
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
Education, certifications, licences and registrations (exact names, registering body, dates; essential in regulated jobs such as nursing, teaching, trades, law or driving), languages and levels, side projects, volunteering, awards, talks, publications. Anything they're proud of that isn't on a CV yet. Also what they never want mentioned. When they ask to keep something private: acknowledge once in a few words, record it (`status: private`, a line in "Never say publicly"), and never name it again in replies, summaries or `jobs/STATUS.md`. Only what they asked to keep private is private; a missing licence or degree is a gap.

### 5. Voice
Ask for one or two things they wrote and liked (a message, a cover letter, a post), and which phrases make them cringe. Fill `me/voice.md`.

### 6. Standing answers
Draft their standing form answers in `me/profile.md`: location, right to work, sponsorship, availability, salary rule, how they heard about roles (if they have a default), pronouns only if they want. Confirm them in one batch.

### 7. First CV
- Build only from `confirmed` facts. If they ask for a CV before phase 3 is done, ask one question first ("Is everything in the CV you gave me still correct?") and only then build. Anything still `check` stays out, or the CV is clearly called a draft and the unconfirmed lines are listed.
- Build `me/cv.json` from the facts (shape: `examples/maya/me/cv.json`; also look at the example closest to their field and language in `examples/`): headline from a title they have held or a plain description of what they do (a target title they have not held only as a marked aim, such as French "Objectif : ..."; never coin a title), a 3 to 4 sentence summary, roles newest first with 2 to 4 bullets each (best first), older roles compacted, skills grouped, education.
- Fit it to their field, not to software: for regulated or non-software work follow "Other fields" in `kit/playbook/cv.md` (licences and registrations near the top, certifications with dates, honest scope such as shift patterns, ward or class size, no "Projects" if the field doesn't use it, Education higher for new graduates and regulated professions, career changers and returners with gaps stated plainly and truthfully). No invented content: all of it from the facts.
- Copy the paper size from the profile into cv.json `"page"`: `"Letter"` for US and Canada, `"A4"` elsewhere (the default guess if they didn't say).
- Set `"lang"` in cv.json (`"en"`, `"es"`, `"fr"`, `"de"`, `"it"`, `"pt"` or `"nl"`) to the CV's language; this sets the section headings in the PDF, the text copy and the checker. For another language, set every heading by hand in `"headings"`. Scripts such as Chinese, Japanese, Arabic or Hebrew need a font file named in `"font"` (see `kit/playbook/cv.md`). Local conventions (photo, personal details, length, letter): `kit/playbook/languages.md`; follow the person and the posting over it.
- If they need CVs in a second language, make `me/cv.<code>.json` (for example `me/cv.es.json`) with its own `"output"` and `"lang"`, and build it with `--base me/cv.<code>.json`.
- `python3 kit/scripts/cv.py` then `python3 kit/scripts/check.py` (add `--base me/cv.<code>.json` for another base). Fix what's flagged. Read the result as a recruiter skimming for ten seconds and improve the top third.
- When the CV is final for now, build it with `--open` and say where it is as in `CLAUDE.md` ("Language"); ask for corrections. Corrections to facts go to `me/facts.md` too. Do not mention backups here.

### 8. Done
- First do the session-end re-read in `CLAUDE.md`, then write `jobs/STATUS.md`: today's date in "Last updated", decisions, open drafts, next moves (no private matter named). Only then set `setup: done` in `me/profile.md`; if phases were skipped (fast path), leave `in progress (next: ...)`.
- With no remote: say once, now, in one calm sentence ("Your files are saved on this computer only; a copy elsewhere, such as a USB stick, protects you if it breaks") and record under Decisions that you told them, with today's date. Never repeat it or offer GitHub unless asked.
- Run `python3 kit/scripts/facts.py --lint`.
- Commit without asking, and push only if there is a remote confirmed private (`CLAUDE.md`, "Publishing safety").
- Offer the next step: run `scout` for openings, or `apply` if they have a link. Mention they can share a job link any time, and that every new fact they mention will be saved.
