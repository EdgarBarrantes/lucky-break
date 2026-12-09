# lucky-break

English | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

A job-search kit that Claude runs for you. You talk; Claude interviews you about your work, keeps a fact bank of everything you have done, and from it makes tailored CVs, form answers and cover letters, tracks your applications, finds openings and helps you prepare for interviews. Every claim traces back to something you said, so nothing on your CV is invented.

I built this during my own job search in 2026 and it helped me land an offer. Sharing the luck. (Edgar)

## What you need

- A paid Claude plan that includes [Claude Code](https://claude.com/claude-code).
- A free GitHub account (github.com). It is where your own private copy of the kit lives.
- About 30 minutes for the first chat. Your current CV or a LinkedIn PDF export helps, but you can start without them.

You do not need to know how to code, and you do not need to install anything to start on the web.

## Start in three steps

1. **Make your own private copy.** On this page, click the green **Use this template** button, then **Create a new repository**. Give it any name, choose **Private**, and click **Create repository**. Do not use **Fork**: a fork of a public repository cannot be made private, and this copy will hold your personal data (your phone number, your pay expectations, your private notes).
2. **Open your copy in Claude Code.** Any one of these works:
   - On the web: go to claude.ai/code and pick your new repository (it will ask you to connect your GitHub account).
   - In the Claude desktop app: start a Code session and choose your repository.
   - In a terminal: `git clone` your repository, `cd` into it and run `claude`.
3. **Say "set me up"** (in your own language). Claude takes it from there.

After about 30 minutes of chatting you will have a profile, a fact bank and a first CV. From then on, paste a job link and say "apply", or ask what to apply to today.

## Languages

Claude talks to you in the language you write in. It writes your CV, letters and form answers in the language of each job posting, unless you say otherwise, and it can keep one base CV per language. CV section headings come ready in English, Spanish, French and German; for any other language the headings can be set by hand. The kit also has notes on CV conventions by country (photo, personal details, length, letters), which Claude treats as hints and not as rules.

## What you can ask

| Say | What happens |
|---|---|
| "set me up" / "update my profile" | The onboarding interview (`setup`) |
| a job link, or "help me apply to X" | Fit verdict, tracker entry, tailored CV, drafted answers, form filled up to Submit (`apply`) |
| "make me a CV for this" | A tailored CV, checked against the posting (`cv`) |
| "find me jobs" | Openings that match your profile, added to the tracker (`scout`) |
| "I have an interview Tuesday" | Research, likely questions mapped to your stories, a mock interview (`prep`) |
| "I also led the X project..." | Saved to your fact bank for next time |

## What Claude will never do

- Press Submit for you, send a message or an email for you, or accept an offer. You do those yourself.
- Invent a skill, a number, a job title or a date. If a fact is not in your fact bank, it does not go on your CV.
- Change your LinkedIn or other public profiles without you approving the exact text.
- Push your data to a public repository. Before it saves your work to GitHub, Claude checks that your repository is private, and if it is not, it keeps the changes on your computer only and tells you how to fix it.

## Privacy

Your data lives only in your own private repository, in the folders `me/` and `jobs/`. Nothing is sent to the author of this kit. Claude reads your files in your Claude session, under your own Claude and GitHub accounts, like any other conversation you have with it.

## What you get

```
me/          your data: profile, fact bank, voice, base CV (cv.json), lessons, source files you shared
jobs/        STATUS.md (notes between chats), tracker CSVs, CV variants and PDFs, postings, company notes, prep
kit/         scripts (cv, check, facts search, tracker) and the playbook Claude follows
.claude/     the skills: setup, apply, cv, scout, prep
examples/    complete fictional examples: Maya (backend engineer, English), Lucía (nurse, Spanish), Claire (executive assistant, French), Jonas (industrial mechanic, German)
```

The scripts are plain Python (`pip install -r requirements.txt`; Claude does this for you): `kit/scripts/cv.py` builds a one-column, ATS-friendly PDF plus a text copy; `check.py` checks it the way an applicant tracking system and an AI screener would; `facts.py` searches your fact bank against a posting; `tracker.py` keeps the applications and prospects CSVs. Prefer Google Sheets for the tracker? Say so during setup.

## Updates

New versions of the kit are released from time to time (see `CHANGELOG.md`). To get one, ask Claude to update the kit, or run `sh kit/update.sh` yourself. It downloads the latest kit (instructions, skills, scripts, examples and this README) and replaces your kit files with it. It never touches your `me/` and `jobs/` folders. It stops if you have changed kit files and not saved those changes yet, so nothing of yours is overwritten by surprise. When it finishes, review what changed and commit it. If your copy came from a different place than this repository, you can give the address (or a folder path) after the command: `sh kit/update.sh <address>`.

## As a plugin

You can also add this repository as a Claude Code plugin marketplace, which makes the skills (`setup`, `apply`, `cv`, `scout`, `prep`) available in any Claude Code session:

```
/plugin marketplace add EdgarBarrantes/lucky-break
/plugin install lucky-break@lucky-break
```

Then `/lucky-break:setup`, `/lucky-break:apply` and so on. Be aware of what this does and does not do: the plugin gives you the skills only. Your data still lives in your own copy of the template, and the playbook and scripts are in that copy. Inside your copy you do not need the plugin at all, because the skills are already there.

## License

MIT
