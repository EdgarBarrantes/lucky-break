#!/bin/sh
# Update the kit (instructions, skills, scripts, plugin) from upstream lucky-break.
# Your data in me/ and jobs/ is never touched.
# Usage: sh kit/update.sh [upstream-git-url]
set -e
UPSTREAM=${1:-https://github.com/EdgarBarrantes/lucky-break.git}
git remote get-url upstream >/dev/null 2>&1 || git remote add upstream "$UPSTREAM"
git fetch --depth 1 upstream main
git checkout upstream/main -- kit .claude .claude-plugin examples CLAUDE.md AGENTS.md README.md LICENSE requirements.txt
git status --short
echo "Kit updated. Review with 'git diff --cached', then commit."
