# lucky-break

A job-search kit that Claude runs for you. You talk; Claude interviews you about your work, builds a fact bank of everything you've done, and from it makes tailored CVs, form answers and cover letters, tracks your applications, finds openings and preps you for interviews. Every claim traces back to something you said, so nothing on your CV is invented.

I built this during my own job search in 2026 and it helped me land an offer. Sharing the luck. (Edgar)

## Start in three steps

1. Click **Use this template**, then **Create a new repository**, and make it **Private** (it will hold your personal data; don't fork it, forks of public repos can't be private).
2. Open your new repo in [Claude Code](https://claude.com/claude-code): on the web at claude.ai/code, in the desktop app, or in a terminal (`git clone` it, `cd` in, run `claude`).
3. Say **"set me up"**. Have your current CV or a LinkedIn PDF export handy (on your profile: More, then Save to PDF). It speeds things up, but isn't required.

After about 30 minutes of chatting you'll have a profile, a fact bank and a first CV. From then on, paste a job link and say "apply", or just ask what to apply to today.

## What you can ask

| Say | What happens |
|---|---|
| "set me up" / "update my profile" | The onboarding interview (`setup`) |
| a job link, or "help me apply to X" | Fit verdict, tracker entry, tailored CV, drafted answers, form filled up to Submit (`apply`) |
| "make me a CV for this" | A tailored one-page CV, checked against the posting (`cv`) |
| "find me jobs" | Openings that match your profile, added to the tracker (`scout`) |
| "I have an interview Tuesday" | Research, likely questions mapped to your stories, a mock interview (`prep`) |
| "I also led the X project..." | Saved to your fact bank for next time |

You always press Submit, send messages and accept offers yourself.

## What's inside

```
me/          your data: profile, fact bank, voice, base CV (cv.json), lessons
jobs/        STATUS.md (handoff between chats), tracker CSVs, CV variants and PDFs, postings, company notes, prep
kit/         scripts (cv, check, facts search, tracker) and the playbook Claude follows
.claude/     the skills: setup, apply, cv, scout, prep
examples/    Maya, a complete fictional example
```

The scripts are plain Python (`pip install -r requirements.txt`): `kit/scripts/cv.py` builds a one-column, ATS-friendly PDF plus a text copy; `check.py` checks it the way an applicant tracking system and an AI screener would; `facts.py` searches your fact bank against a posting; `tracker.py` keeps the applications and prospects CSVs. Prefer Google Sheets? Say so during setup.

## As a plugin

To have the skills in any Claude Code session, add this repo as a plugin marketplace:

```
/plugin marketplace add EdgarBarrantes/lucky-break
/plugin install lucky-break@lucky-break
```

Then `/lucky-break:setup`, `/lucky-break:apply` and so on. Your data still lives in your own private copy of the template.

## Updates

`sh kit/update.sh` pulls the latest kit (instructions, skills, scripts) without touching `me/` or `jobs/`. Review the changes, then commit.

## License

MIT
