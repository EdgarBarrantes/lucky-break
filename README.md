# lucky-break

English | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

A job-search helper that Claude runs for you, made for people who are not programmers: any job, any field. You talk; Claude does the work. It asks about your work, keeps a private list of everything you have done, and from that makes CVs and cover letters for each job, fills in application forms (you press Submit), keeps track of your applications, finds openings and helps you prepare for interviews. Claude is told to use only what you said, so every claim on your CV should trace back to your own words.

I built this during my own job search in 2026. It helped me land an offer in less than three weeks, in the current market. I hope it brings you luck too. (Edgar)

Website: [edgarbarrantes.github.io/lucky-break](https://edgarbarrantes.github.io/lucky-break/)

## What you need

- The Claude desktop app, with a paid Claude plan.
- About 30 minutes for the first chat. Your old CV helps if you have one, but you can start without it.

Nothing else, and nothing technical to know. (Claude uses Python on your computer for the PDF and installs what it needs; without Python your CV opens in your browser and you save it as a PDF. A GitHub account is only for the alternative route at the end.)

## Start

1. **Download the folder.** [Download job-search.zip](https://github.com/EdgarBarrantes/lucky-break/releases/latest/download/job-search.zip). It is one file: a ready-made folder for your job search, with nothing of yours in it.
2. **Unpack it.** Windows: right-click the file and choose **Extract all**. Mac: double-click the file. Then move the folder `job-search` to your Desktop or Documents. If you open it and see only another `job-search` folder, use that inner one.
3. **Open it in Claude and say hello.** In the Claude desktop app, click the **Code** tab, choose the `job-search` folder and type hello or "help me find a job", in your own language. Claude takes it from there.

**Prefer to add it as a plugin?** In the Claude desktop app, click **Customize**, then **Plugins**, then **Add**, then **Add marketplace**. Type `EdgarBarrantes/lucky-break` and confirm. Then click **Install** next to **lucky-break**. With the plugin you start in an empty folder: make a new folder called `job-search`, choose it in the **Code** tab and say hello.

- If adding by name is not offered on your computer: on this page, open **Releases** (on the right), download the file `lucky-break.zip`, then click **Customize**, **Plugins**, **Add**, **Upload plugin** and choose that file.

What has been tested: Claude Code in a terminal on Linux, and automated tests on Windows and Linux. The desktop app and Cowork follow the same plugin system but have had less testing. If you try it there, a first tester's notes are very welcome on the [issues page](https://github.com/EdgarBarrantes/lucky-break/issues).

## What happens next

The first time, Claude chats with you for about 30 minutes: your work, what you are looking for, what you are proud of. At the end you have a first CV. After that, an ordinary day is short: paste a job link and say "apply" and you get a fit check, a CV made for that job and drafted answers to read through. Or ask what to apply to today. Your finished CVs and letters are in the folder `jobs`, then `cv`, then `pdf`.

## Languages

Claude talks to you in the language you write in. It writes your CV, letters and form answers in the language of each job posting, unless you say otherwise. CV headings come ready in English, Spanish, French, German, Italian, Portuguese and Dutch; for any other language they can be set by hand. Claude also has notes on CV customs by country (photo, length, letters) and treats them as hints, not rules.

## What you can ask

| Say | What happens |
|---|---|
| "help me find a job" / "update my profile" | The interview that builds your profile |
| a job link, or "help me apply to X" | Fit verdict, entry in your list, tailored CV, drafted answers, form filled up to Submit |
| "make me a CV for this" | A tailored CV, checked against the posting |
| "find me jobs" | Openings that match your profile, added to your list |
| "look for new jobs for me every Monday and Thursday" | A regular search that leaves a short list ready for you (needs the Claude desktop app's scheduled tasks; Claude offers it once) |
| "I have an interview Tuesday" | Research, likely questions linked to your stories, a mock interview |
| "I also led the X project..." | Saved for next time |

## What Claude is told never to do

These are the kit's rules for Claude. It can still make mistakes, so read what it drafts.

- Press Submit for you, send a message or an email for you, or accept an offer. You do those yourself.
- Invent a skill, a number, a job title or a date. The rule: if it is not in your private list of facts, it does not go on your CV.
- Change your LinkedIn or other public profiles without you approving the exact text.
- Put your data anywhere public. Before it saves a copy online (only if you ever set that up), Claude is told to check that the place is private, and if it cannot confirm that, not to save it and to tell you how to fix it.

## Where your data lives

In the folder you opened, on your computer, whether you use the ready-made folder (`job-search.zip`), the plugin or the template: your profile and facts in `me`, your applications and CVs in `jobs`. Nothing is sent to the author of this kit. Claude reads your files inside your own Claude chat, under Anthropic's terms for your plan, like any conversation with it. There is no automatic backup: copy the folder somewhere safe now and then. More in [PRIVACY.md](PRIVACY.md).

## Updates

New versions come out from time to time (see `CHANGELOG.md`). Update the plugin in Claude (**Customize**, then **Plugins**); the next time you chat in your folder, Claude brings its own files up to date. Your own files are never touched. In a ready-made folder, open it in Claude and say "update lucky-break" (Claude asks first), or download `job-search.zip` again, unpack it and copy your `me` and `jobs` folders into the new folder. An update never replaces `me` or `jobs`.

## Is this for me?

It is for you if you are looking for work in almost any field (a nurse, a mechanic, an assistant, a teacher, a designer), want to talk and have Claude do the writing and paperwork, and are happy to read everything before it goes out. It needs the Claude desktop app and a paid Claude plan.

It is not for you if you are a developer who wants to scan many job boards in bulk or work from dashboards and scripts: developer tools will serve you better. It does not apply for you either: Claude drafts, you press Submit and Send.

## Questions, problems, ideas

Open an issue on the [issues page](https://github.com/EdgarBarrantes/lucky-break/issues). Issues are public: do not paste your CV or any personal data. To report a security problem privately, see [SECURITY.md](SECURITY.md).

## For the technically minded

**What the plugin runs on its own.** At the start of each chat it prints one fixed note (a plain `echo`: no program, no network) that tells Claude what an empty folder or a job-search folder means. In other folders the note says it does not apply.

**In a terminal.** In Claude Code: `/plugin marketplace add EdgarBarrantes/lucky-break`, then `/plugin install lucky-break@lucky-break`. Make an empty folder, `cd` into it, run `claude` and say "help me find a job". Update with `/plugin update lucky-break@lucky-break`. If the folder you open already has other files, everything goes into a `job-search` folder inside it, with a short `CLAUDE.md` pointer note outside.

**The other route: your own private copy on GitHub (template).** For Claude Code on the web (it needs a GitHub repository, a project folder stored on GitHub), or a backup in your own private repository.

1. On this page, click the green **Use this template** button, then **Create a new repository**. Name it, choose **Private**, and click **Create repository**. Do not use **Fork**: a fork of a public repository cannot be made private, and this copy will hold your personal data (phone number, pay expectations, private notes).
2. Open your copy in Claude Code: on the web at claude.ai/code (it asks you to connect your GitHub account), in the desktop app (Code tab), or in a terminal (`git clone` your repository, `cd` into it, run `claude`).
3. Say "help me find a job".

On the web, Claude's work may be saved to a separate branch (a parallel version of your files); at the end of a chat Claude asks you to merge it. Before it pushes, Claude is told to check that your repository is private. On the web, work that has not been pushed is lost when the session ends.

**Updating the template route.** Ask Claude to update the kit, or run `sh kit/update.sh` yourself. It replaces the kit's own files and keeps files you added; `me/` and `jobs/` are never touched. Edits you made to kit files are replaced, so put your own rules in `me/profile.md`. It stops if kit files have unsaved changes and leaves the result staged for you to review (`git diff --cached`). If your copy came from elsewhere: `sh kit/update.sh <address>`.

**What the folder holds.**

```
me/          your data: profile, fact bank, voice, base CV, lessons, files you shared
jobs/        status notes, tracker CSVs, CV variants and PDFs, postings, company notes, prep
kit/         the scripts and the playbook Claude follows
.claude/     the skills: setup, apply, cv, scout, prep (template copy only)
examples/    fictional examples: Maya, Lucía, Claire, Jonas (template copy only)
```

A plugin folder holds only `CLAUDE.md`, `AGENTS.md`, `requirements.txt`, `READ ME.txt`, `kit/`, `me/` and `jobs/`; the skills and `examples/` stay in the plugin.

**The scripts** are plain Python (`pip install -r requirements.txt`; Claude does this for you): `cv.py` builds a one-column PDF that applicant tracking systems (ATS, the software employers use to screen CVs) read well; `letter.py` a one-page letter; `check.py` checks what ATS parsers and AI screeners trip on; `facts.py` searches your fact bank against a posting; `tracker.py` keeps the applications and prospects CSVs (open them in a spreadsheet app, keep the header row). Prefer Google Sheets for the tracker? Say so during setup.

**Contributing.** See [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md).

## License

MIT
