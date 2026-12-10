# Updating lucky-break

Only when the person asks ("update lucky-break", "is there a newer version?"). Ask before downloading anything ("Shall I look for a newer version? Your own files stay as they are."). Say nothing technical. Their `me` and `jobs` folders are never replaced.

First find out which copy this is.
- Git copy (made with "Use this template"): the folder has `.claude-plugin`. Run `sh kit/update.sh` after the person agrees (it stages changes for review; see the script's header).
- Plugin copy: the folder has no `.claude/skills`. The plugin brings the skills and updates itself (in a terminal `/plugin update lucky-break@lucky-break`; in the desktop app, where it was added). The next chat refreshes this folder's files by itself. Nothing to download.
- Ready-made folder (made from `job-search.zip`): has `.claude/skills` and `kit/VERSION` but no `.claude-plugin`. It may have a `.git` folder from Claude saving its work; that does not matter. Follow the steps below.

## Ready-made folder
1. Read `kit/VERSION` (the old version).
2. Download the newest `job-search.zip` into a new temporary folder outside this one, never inside it. Address: `https://github.com/EdgarBarrantes/lucky-break/releases/latest/download/job-search.zip`. Use what exists: `curl -L -o <temp>/job-search.zip <address>`, or PowerShell `Invoke-WebRequest -Uri <address> -OutFile <temp>\job-search.zip`, or Python (`urllib.request.urlretrieve`).
3. Unpack it there (`unzip`, PowerShell `Expand-Archive`, or Python `zipfile`). It holds one kit, not a wrapper folder.
4. Run `python3 <temp>/kit/scripts/install.py <this folder> --update` (Windows: `py` or `python`). It prints `updated: OLD -> NEW`, or `ok: nothing to update` when this folder is already as new or newer. It never touches `me` or `jobs` and never goes back to an older version.
5. Tell the person in one or two sentences: the old and new version, and that their own files are untouched. Delete the temporary folder. Say that a new chat starts with the new instructions.

## No Python, or the download fails
Say plainly how to do it by hand: download job-search.zip again from the lucky-break page, unpack it, copy your `me` and `jobs` folders into the new job-search folder (replace the empty ones), and open the new folder in Claude from now on. Keep the old folder until the new one works.
