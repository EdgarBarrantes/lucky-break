---
name: setup
description: Onboarding interview for the lucky-break job-search kit. Chats with the person, imports their existing CV or LinkedIn export, and builds their profile, fact bank, voice notes and a first CV. Use when me/profile.md says setup is not done, or when they ask to set up, redo or update their profile, or share a big batch of new career facts.
---

# Setup: from a chat to a fact bank and a first CV

Paths are relative to the person's lucky-break repository (the folder with `me/profile.md`). If the current folder isn't one, ask where it is, or offer to start one from the template (github.com/EdgarBarrantes/lucky-break, "Use this template", private).

Aim: a usable base CV and a profile good enough to apply in the first sitting (about 30 minutes of their time). Depth comes later; the fact bank grows with every application.

Before starting, read `kit/playbook/setup-interview.md` (question bank and how to write facts) and look at `examples/maya/me/` for what finished files look like.

## How to run the interview

- Friendly and quick. Ask in small batches (3 to 5 questions), never a wall of 30. Use multiple-choice questions where answers are predictable (work setup, employment type, urgency).
- After each batch, write what you learned to the files straight away, so nothing is lost if the chat ends. Update the `setup:` line in `me/profile.md` to `in progress (next: <phase>)`, so a new chat resumes there.
- Their words, not yours. Write facts as they said them, tidied. Ask "anything you'd add?" rather than putting words in their mouth.
- Dig for specifics: what exactly they did (not the team), for whom, with what, and what changed. Ask for real numbers but never push for invented ones; "no number" is a fine answer.
- If they get tired, stop at a phase boundary, save, and say what's left.

## Phases

### 0. Ground rules (one message)
- Check the repository is private (`git remote -v`, and if possible the GitHub visibility). If it's public, warn them: it will hold personal data.
- `pip install -r requirements.txt` if `reportlab` is missing.
- Tell them what will happen: import what they have, a short interview, then a first CV.

### 1. Import what exists (fastest path)
Ask for any of: their current CV (PDF or Word), a LinkedIn profile export (on their profile: "More" then "Save to PDF"), a portfolio or personal site, GitHub or other public work. Read everything you get. Draft:
- `me/profile.md` identity lines.
- One fact per role, project, award or notable thing in `me/facts.md`, all with `status: check` (you drafted them).
- A list of what's unclear or missing, to ask in phase 3.
If they have nothing, skip to phase 2 and build from the conversation.

### 2. Targets and logistics
Fill "Work rights", "What I'm looking for", "Never say publicly" and "How Claude works with me" in `me/profile.md`. Cover: target titles (offer 2 or 3 options based on their history), work setup and cities, employment types, pay floor and target, urgency, right to work and sponsorship, notice period, anything that must stay off public pages.
For pay, if they don't know their market, say you'll research it per application, and record their floor.

### 3. Walk through the work
For each role, newest first (older or less relevant roles get less time):
- Confirm the drafted facts (`check` to `confirmed`) or correct them.
- Ask the role questions from the question bank: what they owned, proudest piece of work, tools, who they worked with, a problem they solved, any real numbers, why they left (a short neutral line).
- Then the cross-cutting ones: a failure and what changed, a disagreement handled well, leading or mentoring, something they made faster, cheaper or simpler.
Each answer becomes a fact (or improves one). Write the `cv` bullet and `story` for each.

### 4. Everything else
Education, certifications, languages, side projects, volunteering, awards, talks, publications. Anything they're proud of that isn't on a CV yet. Also what they never want mentioned (`status: private`, and a line in "Never say publicly").

### 5. Voice
Ask for one or two things they wrote and liked (a message, a cover letter, a post), and which phrases make them cringe. Fill `me/voice.md`.

### 6. Standing answers
Draft their standing form answers in `me/profile.md`: location, right to work, sponsorship, availability, salary rule, how they heard about roles (if they have a default), pronouns only if they want. Confirm them in one batch.

### 7. First CV
- Build `me/cv.json` from the facts (shape: `examples/maya/me/cv.json`): headline from their top target title, a 3 to 4 sentence summary, roles newest first with 2 to 4 bullets each (best first), older roles compacted, skills grouped, education.
- `python3 kit/scripts/cv.py` then `python3 kit/scripts/check.py`. Fix what's flagged. Read the result as a recruiter skimming for ten seconds and improve the top third.
- Share the PDF with them and ask for corrections. Corrections to facts go to `me/facts.md` too.

### 8. Done
- Set `setup: done` in `me/profile.md`. Write `jobs/STATUS.md` (decisions made, next moves).
- Run `python3 kit/scripts/facts.py --lint`.
- Commit and push.
- Offer the next step: run `scout` for openings, or `apply` if they have a link. Mention they can share a job link any time, and that every new fact they mention will be saved.
