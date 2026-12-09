---
name: git-easy-mode
description: Use when the user wants git done plainly, beginner-style.
---

# Git, easy mode

For "save my work", "put this on GitHub", "undo that", "make a PR", or any git ask from someone who
does not want git jargon. Do the git yourself; explain each step in one plain sentence.
For gh CLI depth (reviews, releases) use the `github` skill; for agents-in-CI setup see
`references/agent-ci-standard.md`.

## Words to use (say the plain word, show the git word once)
- repo = project folder that remembers history
- commit = save point
- branch = safe copy to try things in
- push / pull = upload / download changes
- pull request (PR) = "please merge my copy into main", with a review

## Rules
1. Look before acting: `git status -sb` and `git remote -v` first, every time. Tell the user what you see in
   one line ("you're on main, 3 files changed, not uploaded yet").
2. Never work on main for anything non-trivial: `git switch -c <short-task-name>`. Main stays working.
3. Before any commit, check for secrets: `git diff --cached --name-only` for .env, keys, tokens. Add a
   .gitignore if missing. A pushed secret must be rotated; deleting the commit is not enough.
4. Commit messages: one plain line saying what changed and why.
5. Destructive commands (`reset --hard`, `push --force`, `clean -fd`, `branch -D`, `restore` on unstaged
   work) need the user's yes, after saying in plain words what will be lost. Prefer `git stash` or a
   backup branch (`git branch backup-<date>`) first.
6. One thing at a time: do the step, show the short result, say what's next.

## Recipes
- Start tracking a folder: `git init -b main`, add .gitignore, `git add -A`, `git commit -m "first save"`.
- Put it on GitHub: `gh repo create <name> --private --source . --push` (private by default; public only
  if asked). If gh not logged in: `gh auth login` (user does the browser step).
- Save point: `git add -A && git commit -m "..."` then `git push` (first time: `git push -u origin HEAD`).
- Get teammates' changes: `git pull --ff-only`; if it refuses, explain ("both sides changed") and offer
  a merge, don't pick silently.
- Undo unsaved edits to one file: `git restore <file>` (staged: `git restore --staged <file>` first).
- Undo the last commit but keep the work: `git reset --soft HEAD~1` (only if not pushed).
- Undo a pushed commit: `git revert <sha>` (safe, adds a new commit). Never force-push shared branches.
- Make a PR: on a branch, push, then `gh pr create --fill`; give the user the URL.
- "What happened here?": `git log --oneline -15`, then summarize it in plain words.
- Copy someone's repo: `git clone <url>` = copy to this computer; fork = copy to your GitHub account.

## Pitfalls
- `git push origin main` fails on new repos made with `master`: use `git init -b main` or
  `git config --global init.defaultBranch main`.
- No identity set: `git config --global user.name/email`; for privacy use the
  `<id>+<login>@users.noreply.github.com` address from `gh api user`.
- Merge conflict: show the conflicted files, explain the two versions, ask which to keep for anything
  non-obvious.
