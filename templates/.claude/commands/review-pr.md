---
description: Fresh-context review of a pull request
argument-hint: <pr-number>
---
Review PR #$ARGUMENTS. Run this in a NEW session, not the one that wrote the code.

1. `gh pr view $ARGUMENTS` and `gh pr diff $ARGUMENTS`; read the linked issue.
2. Check: does it meet the acceptance criteria? bugs, security, missing tests, CLAUDE.md rules,
   readability and maintainability (small methods, clear names, no needless complexity).
3. `gh pr checks $ARGUMENTS`: note any failing CI.
4. Post one review comment with `gh pr review $ARGUMENTS --comment -b "..."`: findings ranked by
   severity, each with file:line and a suggested fix. Advisory only; never approve or merge.
