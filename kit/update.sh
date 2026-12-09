#!/bin/sh
# Update the kit (instructions, skills, scripts, plugin, docs, example) from upstream lucky-break.
# Your own data in me/ and jobs/ is never touched.
# Usage: sh kit/update.sh [upstream-git-url-or-folder]
# Run it when your kit files are committed; it stages the changes and you commit them after a look.
set -e

PATHS="kit .claude .claude-plugin .github examples CLAUDE.md AGENTS.md README.md README.es.md README.fr.md
README.de.md CHANGELOG.md LICENSE requirements.txt"

# A folder given as the address must still work after we change directory.
if [ -n "$1" ] && [ -d "$1" ]; then UPSTREAM=$(cd "$1" && pwd); else UPSTREAM=$1; fi

TOP=$(git rev-parse --show-toplevel 2>/dev/null) || { echo "This is not a git folder. Run the update from your lucky-break folder."; exit 1; }
cd "$TOP"

if [ -n "$(git status --porcelain --untracked-files=no -- $PATHS)" ]; then
  echo "You have uncommitted changes in the kit files. Commit or undo them first, then run the update again:"
  git status --short --untracked-files=no -- $PATHS
  exit 1
fi

if git remote get-url upstream >/dev/null 2>&1; then
  [ -z "$UPSTREAM" ] || git remote set-url upstream "$UPSTREAM"
else
  git remote add upstream "${UPSTREAM:-https://github.com/EdgarBarrantes/lucky-break.git}"
fi
git fetch --depth 1 upstream main

# Only ask for paths that exist upstream (an older or newer release may not have them all).
HAVE=""
for p in $PATHS; do
  if git cat-file -e "upstream/main:$p" 2>/dev/null; then HAVE="$HAVE $p"; fi
done

# Files we have that upstream deleted.
git diff --name-only --diff-filter=D HEAD upstream/main -- $PATHS | while IFS= read -r f; do
  echo "removed: $f"
  git rm -q -- "$f"
done

# shellcheck disable=SC2086
git checkout upstream/main -- $HAVE
git status --short
echo "Kit updated. Review with 'git diff --cached', then commit."
