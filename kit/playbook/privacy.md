# Privacy: checking and fixing repository visibility

The person's folder holds personal data. A plain folder with no remote has nothing to check and nothing to push. If it has a remote, nothing may be pushed until the remote is confirmed private. `CLAUDE.md`, "Publishing safety", has the rule; this is the detail.

## Checking, in order
1. `gh repo view --json visibility` (needs the GitHub CLI, often missing in cloud sessions).
2. An anonymous request to `https://api.github.com/repos/<owner>/<repo>` (take owner and repo from `git remote -v`). HTTP 404 means private or missing. HTTP 200 with `"private": false` means public.
3. Ask the person: "Open your repository page on GitHub. Does it show Private next to its name?" Their clear yes counts as confirmed. Never leave them stuck: one of these three always works.

## If it is public
- A repository the person owns: Settings, then Danger zone, then Change visibility, then Make private.
- A fork of a public repository cannot be made private. Create a private copy with "Use this template" (Create a new repository, Private), move `me/` and `jobs/` into it, and work there from now on.
- Personal data may already have been pushed while the repository was public or a fork. The old copy keeps it in its history, even after you delete the files. After the move, ask the person to delete the public copy (Settings, then Danger zone, then Delete this repository).

## Cloud and web sessions
- Work must be in a repository that can be pushed. If the job-search folder has no remote in a cloud session, tell the person at the start that this chat's work cannot be kept and that the plugin is meant for their own computer.
- The checkout is a temporary cloud sandbox. Work that is committed but not pushed is lost when the session ends, so a long interview can vanish. Settle visibility in setup phase 0, before the interview, and push as soon as it is confirmed private.
- If it cannot be confirmed, keep working, tell the person plainly (in everyday words) what is at stake, and ask them to check their page on GitHub before the session ends.
- In some environments, such as Claude Code on the web, your work is pushed to a session branch (for example `claude/...`), not the default branch. At the end of the session say so, and ask the person to merge it (or open and merge the pull request), so the next chat starts from it.

## No remote
Commit locally and say nothing in the first hello, after the CV or mid-session. The one backup sentence and its `offered:` line are in `CLAUDE.md`, "Publishing safety". If they ask whether things are saved, answer yes. Do not offer GitHub or a "private repository" unless they ask.
