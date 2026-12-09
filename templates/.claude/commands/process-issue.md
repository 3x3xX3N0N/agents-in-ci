---
description: Plan, code, test and open a PR for one GitHub issue
argument-hint: <issue-number>
---
Work on GitHub issue #$ARGUMENTS.

PLAN
1. `gh issue view $ARGUMENTS` and read every comment.
2. Look for earlier work: scratchpads/, `gh pr list --search "$ARGUMENTS" --state all`.
3. Think hard. Break the issue into small tasks. Write the plan to scratchpads/issue-$ARGUMENTS.md with a link to the issue.

CREATE
4. `git switch -c issue-$ARGUMENTS-<short-name>` (never work on main).
5. Implement task by task; small commits with clear messages.

TEST
6. Run the full test suite and linter (commands in CLAUDE.md). Fix failures yourself.
7. If UI changed, check it in a browser (Playwright/Puppeteer MCP) and save screenshots.

DEPLOY
8. Push and open a PR with `gh pr create`, using the PR template, "Closes #$ARGUMENTS".
9. Report the PR URL. Do not merge.
