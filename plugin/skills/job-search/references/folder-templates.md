# Folder templates

## Choosing the folder (folder mode only)

1. `me/profile.txt` (or `me/profile` with the older ending md) exists in the opened folder: this is their job-search folder. Work here.
2. Else `job-search/me/profile.txt` (or with the older ending md) exists: work inside `job-search/` for everything, every chat, and never ask about it.
3. Else the opened folder is empty, or holds only a few loose documents (an old CV as pdf, doc, docx, odt, rtf, pages, or a text file named like a CV) and hidden system files: set up here. Read those documents as the person's material, and use nothing else without asking. A file you cannot read (Word, Pages and similar): do not guess, ask them to paste its text into the chat.
4. Else it is a home folder, a drive root, or a folder that looks like a software project (code, build files, a hidden git folder next to other files): do not set up here and do not scatter files. Ask in one plain sentence: shall I keep your job search in a new folder called job-search inside this one, or would you rather open a new empty folder? On their yes, use the subfolder.
5. Any other folder with files in it (photos, school work, anything): make `job-search/` inside it, work there, and ask nothing.

Chat mode has no folder: the same content lives in the one file described in `portable-file`, and this file's templates are what its sections start from.

## Files from an earlier version

An earlier version of this helper saved the person's files with names ending in md instead of txt: the profile, the fact bank, the voice, the lessons, the status file, the postings and the interview briefs. Read such files as the same files. On the next write of one, save it under the new name (ending in txt) and remove nothing unasked: the older file stays, and say once, in plain words, that the old copy can be deleted when they like. Never ask them to rename anything.

## Creating the files

Create these files, with the exact content shown, in the job-search folder, when they do not exist (not even with the older ending md; in chat mode, each one starts the matching section of `my-job-search.txt`). Write each file once, with your file tools; never overwrite one that exists. Create the folders by writing a file in them (the empty folders `jobs/cv`, `jobs/letters`, `jobs/postings` and `jobs/prep` get a short placeholder note, see the end). Write no instruction file for Claude and use no git. Do this quietly: the person is told nothing about files.

## me/profile.txt

```markdown
# Profile

setup: not started

## Identity (exactly as it should appear)
- Name on CV:
- Headline (one line):
- Email:
- Phone:
- Profiles and sites (LinkedIn, portfolio):
- Location for CV and public pages:
- Location for application forms (can be more precise):
- Time zone:
- Spoken languages and levels:

## Work rights and availability
- Allowed to work in (countries or regions):
- Needs a work permit or visa:
- Notice period or earliest start:

## What I'm looking for
- Target roles (titles), in priority order:
- Must-haves:
- Deal-breakers:
- Work setup (remote, hybrid, on site; which cities; travel):
- Employment types (employee, contract, freelance, part-time):
- Pay floor and target (currency; gross or net; per year, month or hour):
- How to answer salary questions:
- Companies, industries or missions I'd love:
- Companies or industries to avoid:
- Urgency (how soon income matters):

## Never say publicly
-

## Standing answers (used in forms without asking)
-

## My own rules for Claude
-

## How Claude works with me
- Draft first, or ask first:
- Browser Claude can use to fill forms (Claude in Chrome, built-in browser, none):
- CV paper size (A4 or Letter):
- Language Claude talks to me in:
- Language(s) for CVs and applications:
```

The `setup:` line is one of `not started`, `in progress (next: <phase>)`, `done`. Keep it in English.

## me/facts.txt

```markdown
# Fact bank

One section per fact. Format: see the setup reference ("Writing a fact").
```

## me/voice.txt

```markdown
# How I write

## My style

## Phrases that sound fake to me (never use)

## Notes from my rewrites
```

## me/lessons.txt

```markdown
# Lessons

What outcomes taught: rejections, what worked, what to change.
```

## jobs/STATUS.txt

```markdown
# Status

Updated:

## In flight

## Open drafts

## Next moves

## Decisions
```

## jobs/applications.csv

Write exactly this one header line and nothing else:

```csv
date_applied,company,role,link,source,contact,location,comp_asked,cv_used,status,last_update,next_step,next_step_date,notes
```

## jobs/prospects.csv

Write exactly this one header line and nothing else:

```csv
added,priority,company,role,link,location,pay,why,gaps,status,added_by
```

## READ ME.txt

Five lines, written in the person's language once you know it (English until then). The folder names are in English.

```text
This folder holds your job search.
Open it in Claude and say hello: Claude picks up where you left off.
Your CVs are in the folder "jobs", then "cv", and your letters in "jobs", then "letters". Double-click one to open it in your browser, then print it and choose "Save as PDF". If the page shows a date or a file name at the top or bottom, untick "Headers and footers" in the print window.
The other folders are Claude's working files and hold personal details. Share only your CV and letter files.
Make a copy of this whole folder now and then, for example on a USB stick that only you use.
```

## Placeholder notes

Write a one-line text file in each of `jobs/cv/`, `jobs/letters/`, `jobs/postings/`, `jobs/prep/` and `me/source/` named `notes.txt`, saying what the folder is for (for example "Your CVs and letters go here."). Delete nothing. CVs go in `jobs/cv/` and letters in `jobs/letters/`.
