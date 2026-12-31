#!/bin/bash
# copies the working folder into the git clone (staging), without leftovers
set -e
cd /home/claude/site/repo; [ "$(git branch --show-current)" = staging ] || exit 1
find . -mindepth 1 -maxdepth 1 ! -name .git ! -name LICENSE -exec rm -rf {} +
cd /home/claude/palavras-de-portugal && find . -name __pycache__ -prune -o -type f -print | tar cf - -T - | tar xf - -C /home/claude/site/repo
cd /home/claude/site/repo; git add -A; git status --short | awk '{print $1}' | sort | uniq -c
