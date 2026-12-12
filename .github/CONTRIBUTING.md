# Contributing to lucky-break

Thank you for helping. lucky-break is written instructions that Claude follows. Nothing in it runs.

## Layout

```
plugin/                 the only folder submitted to Anthropic's plugin directory
  .claude-plugin/       plugin.json and icon.png
  skills/job-search/    SKILL.md (core rules) and references/ (one file per kind of request)
  README.md  LICENSE.txt  PRIVACY.md
.claude-plugin/         marketplace.json at the repo root, pointing at ./plugin
docs/                   the website, in four languages
examples/               fictional people (sources only, not shipped)
tools/                  bundle.py and tests.py (repo-only, not shipped)
```

## The allowed-file rule, and why

For publishers that are not verified organizations, the plugin directory accepts only these files in a plugin folder: Markdown, plain text, JSON, YAML, and PNG, JPEG, GIF, WebP, ICO or simple SVG images. No scripts, hooks, package lists, build files, fonts, PDFs or HTML files. Plugin Markdown holds no lines of code outside fenced blocks, and the text never tells Claude to run a command, add software or fetch something to run. Files other than images stay under 500 KiB together. No `CLAUDE.md`, `AGENTS.md` or `.claude/skills` folders inside `plugin/`. Anything the plugin uses lives inside `plugin/`. HTML templates (the CV and the letter) live inside fenced blocks in Markdown files.

Keep `SKILL.md` under about 2000 words and name every file of `references/` in it. Write plain words for people who are not programmers. No em dashes or en dashes anywhere in tracked text.

## The directory's word check

The directory runs a check that matches words in the plugin's text files and fails on anything that looks like a download, a web address, a bare domain or an email address. It reads words, not meaning, so harmless text can be flagged (a file name ending in md reads as a country domain, `window.top` as an address). Plugin text must therefore avoid:

- Any `word.word` token other than a number, or a file name ending in txt, csv or html. Reference files are named without their ending in prose (`references/setup`), and so is every older md file name. Never write the ending dotted; say "ending in md".
- Angle-bracket path patterns, CSS values with a decimal and a unit (write 10pt, not 10.5pt), Markdown links of any kind, the words web address, URL, href, http, www, domain and download.
- The word "link" where "the posting" or "the job ad" reads as well. It stays in the CSV headers and in the person's own words.
- Job boards or tools written like a domain (write InfoJobs, not the form with a country ending). LICENSE.txt is exempt; plugin.json's own address fields are required by the manifest.

`python3 tools/tests.py` checks all of this.

## Never share personal data here

Issues and pull requests are public. Do not paste a real CV, profile or fact bank. Use made-up details or the people in `examples/`. Every example person is fictional.

## How to test

`python3 tools/tests.py` must end with all checks passed. Also run `claude plugin validate --strict plugin` and `claude plugin validate .`. For a live check, run Claude with `--plugin-dir plugin` in an empty folder (no shell tool allowed) and say "help me find a job".

## How to release

1. Bump `version` in `plugin/.claude-plugin/plugin.json` and add a section at the top of `CHANGELOG.md` with the same version.
2. Run the tests and the two validate commands.
3. Build the ready-made folder: `python3 tools/bundle.py` writes `dist/job-search.zip` and `dist/lucky-break-plugin.zip` (not tracked; the second is the plugin folder at the zip root, for Upload plugin in Claude's Customize, Plugins). Attach both to the GitHub release; the READMEs and the website link to `releases/latest/download/job-search.zip` and `.../lucky-break-plugin.zip`.
4. Tag the release.
