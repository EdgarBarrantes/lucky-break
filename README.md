# lucky-break

English | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

A job-search kit that Claude runs for you. You talk; Claude interviews you about your work, keeps a fact bank of everything you have done, and from it makes tailored CVs, form answers and cover letters, tracks your applications, finds openings and helps you prepare for interviews. Claude is told to use only what you said, so every claim on your CV should trace back to your own words.

I built this during my own job search in 2026. It helped me land an offer in less than three weeks, in the current market. I hope it brings you luck too. (Edgar)

## What you need

- A paid Claude plan that includes [Claude Code](https://claude.com/claude-code).
- About 30 minutes for the first chat. Your current CV or a LinkedIn PDF export helps, but you can start without them.
- Python on your computer, to build the PDF of your CV. Claude installs the two small packages it needs itself. If Python itself is missing, Claude still makes your CV (it opens in your browser, where you can save it as a PDF) and on Windows can offer to install Python for you (not on every computer).
- A free GitHub account (github.com), but only for the second route below.

You do not need to know how to code.

## Start (the easy way): the plugin

1. **Add the plugin.**
   - In the Claude desktop app or on claude.ai: **Customize**, then **Plugins**, then **Add**, then **Add marketplace**. Enter `EdgarBarrantes/lucky-break`, then install **lucky-break**.
   - In Claude Code in a terminal: `/plugin marketplace add EdgarBarrantes/lucky-break`, then `/plugin install lucky-break@lucky-break`.
   - Menu names can change; you can always find the plugin by the name of this repository, EdgarBarrantes/lucky-break.
2. **Make a new, empty folder** for your job search (for example "job-search" in Documents) and open it in Claude. Not a folder that holds other projects, and not your whole home folder (Claude will ask for an empty folder if so). In the desktop app: the Code tab, then choose the folder. In a terminal: `cd` into the folder and run `claude`.
3. **Say "set me up"** (in your own language). Claude puts everything it needs into that folder and takes it from there.

After about 30 minutes of chatting you will have a profile, a fact bank and a first CV. From then on, paste a job link and say "apply", or ask what to apply to today.

What has been tested: Claude Code in a terminal on Linux, and automated tests on Windows and Linux. Cowork and the desktop app follow the same plugin system but have had less testing. Reports are welcome on the [issues page](https://github.com/EdgarBarrantes/lucky-break/issues).

## The other way: your own private copy on GitHub (template)

Pick this if you want to use Claude Code on the web (it needs a GitHub repository, which is a project folder stored on GitHub), or if you want your job search backed up in your own private GitHub repository.

1. **Make your own private copy.** On this page, click the green **Use this template** button, then **Create a new repository**. Give it any name, choose **Private**, and click **Create repository**. Do not use **Fork**: a fork of a public repository cannot be made private, and this copy will hold your personal data (your phone number, your pay expectations, your private notes).
2. **Open your copy in Claude Code**: on the web at claude.ai/code (it asks you to connect your GitHub account), in the desktop app (Code tab), or in a terminal (`git clone` your repository, `cd` into it, run `claude`).
3. **Say "set me up"** (in your own language).

On the web, and in some other environments, Claude's work may be saved to a separate branch (a parallel version of your files). At the end of a chat Claude will say so and ask you to merge it (or to open and merge a pull request), so your next chat starts from it.

## Languages

Claude talks to you in the language you write in. It writes your CV, letters and form answers in the language of each job posting, unless you say otherwise, and it can keep one base CV per language. CV section headings come ready in English, Spanish, French, German, Italian, Portuguese and Dutch; for any other language the headings can be set by hand. The kit also has notes on CV conventions by country (photo, personal details, length, letters), which Claude treats as hints and not as rules.

## What you can ask

| Say | What happens |
|---|---|
| "set me up" / "update my profile" | The onboarding interview (`setup`) |
| a job link, or "help me apply to X" | Fit verdict, tracker entry, tailored CV, drafted answers, form filled up to Submit (`apply`) |
| "make me a CV for this" | A tailored CV, checked against the posting (`cv`) |
| "find me jobs" | Openings that match your profile, added to the tracker (`scout`) |
| "I have an interview Tuesday" | Research, likely questions mapped to your stories, a mock interview (`prep`) |
| "I also led the X project..." | Saved to your fact bank for next time |

## What Claude is told never to do

These are the kit's rules for Claude. Claude can still make mistakes, so read what it drafts before you use it.

- Press Submit for you, send a message or an email for you, or accept an offer. You do those yourself.
- Invent a skill, a number, a job title or a date. The rule: if a fact is not in your fact bank, it does not go on your CV.
- Change your LinkedIn or other public profiles without you approving the exact text.
- Push your data to a public repository. Before it saves your work to GitHub, Claude is told to check that your repository is private, and if it cannot confirm that, not to push and to tell you how to fix it. It may ask you to look at your repository page and tell it what you see. On the web, work that has not been pushed is lost when the session ends, so Claude settles this at the start, before the interview.

## Where your data lives

Everything is in `me/` and `jobs/`: in the folder you opened (plugin route) or in your private repository (template route). Nothing is sent to the author of this kit. Claude reads your files inside your own Claude session, under Anthropic's terms for your plan, like any other conversation you have with it. With the plugin route nothing leaves your computer except through that Claude session. There is no automatic backup: copy the folder somewhere safe now and then. More in [PRIVACY.md](PRIVACY.md).

## What you get

```
me/          your data: profile, fact bank, voice, base CV (cv.json), lessons, source files you shared
jobs/        STATUS.md (notes between chats), tracker CSVs, CV variants and PDFs, postings, company notes, prep
kit/         scripts (cv, letter, check, facts search, tracker) and the playbook Claude follows
.claude/     the skills: setup, apply, cv, scout, prep (template copy only)
examples/    complete fictional examples: Maya (backend engineer, English), Lucía (nurse, Spanish), Claire (executive assistant, French), Jonas (industrial mechanic, German)
```

In a plugin folder there is no `.claude/`: the skills come from the plugin. If the folder you open already has other files, everything goes into a `job-search` folder inside it, and a short `CLAUDE.md` note is placed in the folder you opened, pointing to the `job-search` folder inside it.

The scripts are plain Python (`pip install -r requirements.txt`; Claude does this for you): `kit/scripts/cv.py` builds a one-column, ATS-friendly PDF plus a text copy; `letter.py` makes a one-page PDF of a cover letter; `check.py` checks the things ATS parsers and AI screeners commonly trip on; `facts.py` searches your fact bank against a posting; `tracker.py` keeps the applications and prospects CSVs, which you can also open in a spreadsheet app (keep the header row and save as CSV). Prefer Google Sheets for the tracker? Say so during setup.

## Updates

New versions of the kit are released from time to time (see `CHANGELOG.md`).

- **Plugin route:** update the plugin in Claude (**Customize**, then **Plugins**, or `/plugin update lucky-break@lucky-break` in the terminal). The next time you chat in your folder, Claude brings the kit files up to date on its own. Your `me/` and `jobs/` are never touched.
- **Template route:** ask Claude to update the kit, or run `sh kit/update.sh` yourself. It replaces the kit's own files with the latest version and keeps files you added. Your `me/` and `jobs/` are never touched. Edits you made to kit files (such as `CLAUDE.md` or the skills) are replaced, so put your own rules in `me/profile.md`. It stops if kit files have unsaved changes, and leaves the result staged for you to review and commit (ask Claude, or run `git diff --cached`). If your copy came from a different place, give the address after the command: `sh kit/update.sh <address>`.

## Is this for me?

- It needs a paid Claude plan that includes Claude Code.
- Claude can be wrong. Read everything it drafts before you send it.
- It does not apply for you or press Submit. You do that.
- CV headings come ready in seven languages (English, Spanish, French, German, Italian, Portuguese, Dutch); for other languages they can be set by hand.

## Questions, problems, ideas

Open an issue on the [issues page](https://github.com/EdgarBarrantes/lucky-break/issues). Issues are public: do not paste your CV or any personal data. To report a security problem privately, see [SECURITY.md](SECURITY.md).

## Contributing

See [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md).

## License

MIT
