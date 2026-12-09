#!/bin/sh
# Update the kit (instructions, skills, scripts, plugin, docs, examples) from upstream lucky-break.
# Usage: sh kit/update.sh [upstream-git-url-or-folder]
#
# What it does:
# - For template copies. In a plugin copy (no .claude/skills/setup, but kit/VERSION) it says so and does nothing.
# - Works from any folder inside your lucky-break repository.
# - Stops if kit files have uncommitted changes. Commit or undo them first.
# - Downloads the latest release from the address you give, else from the saved one
#   (the "upstream" remote), else from GitHub. The address is saved only after a download worked.
#   If the download fails it says so and changes nothing.
# - Replaces every file listed in the new kit/MANIFEST, including edits you committed to them.
# - Removes only files that the old MANIFEST listed and the new one does not.
#   If you have no old MANIFEST, it removes nothing and lists the files you may want to delete.
# - Keeps every file you added yourself. If an untracked file of yours has the name of a new
#   kit file, it is left alone and reported.
# - Never touches me/ or jobs/.
# - Stages the changes and tells you to review them (git diff --cached) and commit.
set -e
set -f

DEFAULT=https://github.com/EdgarBarrantes/lucky-break.git
# Only used to find kit files when there is no old MANIFEST.
PATHS="kit .claude .claude-plugin hooks .github examples CLAUDE.md AGENTS.md README.md README.es.md README.fr.md README.de.md PRIVACY.md SECURITY.md CHANGELOG.md LICENSE requirements.txt .gitignore .gitattributes"

# A folder given as the address must still work after we change directory.
if [ -n "$1" ] && [ -d "$1" ]; then GIVEN=$(cd "$1" && pwd); else GIVEN=$1; fi

HOME_DIR=$(cd "$(dirname "$0")/.." && pwd)
if [ ! -f "$HOME_DIR/.claude/skills/setup/SKILL.md" ] && [ -f "$HOME_DIR/kit/VERSION" ]; then
  echo "This copy is updated through the lucky-break plugin, not with update.sh. Nothing changed."
  exit 0
fi

TOP=$(git rev-parse --show-toplevel 2>/dev/null) || { echo "This is not a git folder. Run the update from your lucky-break folder."; exit 1; }
cd "$TOP"

SAVED=$(git remote get-url upstream 2>/dev/null || true)
URL=${GIVEN:-${SAVED:-$DEFAULT}}

OLD=$(git show HEAD:kit/MANIFEST 2>/dev/null || true)
if [ -n "$OLD" ]; then MINE=$OLD; else MINE=$(git ls-files -- $PATHS); fi
if [ -n "$(git status --porcelain --untracked-files=no -- $MINE)" ]; then
  echo "You have uncommitted changes in the kit files. Commit or undo them first, then run the update again:"
  git status --short --untracked-files=no -- $MINE
  exit 1
fi

if ! git fetch -q --depth 1 "$URL" main 2>/dev/null; then
  echo "Could not download the update from $URL. Check your internet connection or the address, then try again."
  exit 1
fi
NEW=$(git show FETCH_HEAD:kit/MANIFEST 2>/dev/null) || { echo "The download from $URL has no kit/MANIFEST, so it is not a lucky-break release."; exit 1; }
git remote set-url upstream "$URL" 2>/dev/null || git remote add upstream "$URL"

in_list() { printf '%s\n' "$2" | grep -qxF -- "$1"; }

if [ -n "$OLD" ]; then
  for f in $OLD; do
    case $f in me/*|jobs/*) continue ;; esac
    if ! in_list "$f" "$NEW" && git ls-files --error-unmatch -- "$f" >/dev/null 2>&1; then
      echo "removed: $f"
      git rm -q -- "$f"
    fi
  done
else
  for f in $MINE; do
    in_list "$f" "$NEW" || echo "not in the new kit (delete it if it is not yours): $f"
  done
fi

TAKE=""
for f in $NEW; do
  case $f in me/*|jobs/*) continue ;; esac
  if [ -e "$f" ] && ! git ls-files --error-unmatch -- "$f" >/dev/null 2>&1; then
    echo "kept yours, not replaced (a new kit file has the same name): $f"
  else
    TAKE="$TAKE $f"
  fi
done
[ -z "$TAKE" ] || git checkout FETCH_HEAD -- $TAKE

git status --short
echo "Kit updated. Review with 'git diff --cached', then commit."
