# Map: GitHub basics -> GitHub with coding agents (11 videos)

Source transcripts are not redistributed; fetch any of them from the YouTube links. Timestamps below point into each video.

## 1. Coverage matrix (X = covered, timestamp = where)

Topic                     | el3F  | a9u2 | y-an | hwP7 | nFMG  | 7pKN | SJoL | FjHt  | 1GVB | onVn | -yKA
--------------------------|-------|------|------|------|-------|------|------|-------|------|------|-----
Repo / what GitHub is     | 1:30  | 1:00 | 1:08 | 0:00 | 12:50 |      |      |       |      |      |
Commits                   | 4:09  |      | 3:09 | 0:19 | 12:15 |      |      | 8:45  |      | 3:53 |
Branches                  | 5:53  | 2:44 | 3:38 | 1:00 | 15:00 |      |      | 16:25*|      | 3:58 |
Pull requests / merge     | 7:37  | 5:20 | 4:05 | 1:27 |       | 3:58 | 3:37 | 11:50 | 1:50 | 4:03 | 3:53
git CLI (add/commit/push) |       | 7:05 | 2:06 |      | 5:00+ |      |      |       |      |      |
remote / push / pull      |       |      | 4:41 |      | 13:50 |      |      |       |      |      |
clone / fork              | 9:11  | 7:55 |      |      | 27:55 |      |      |       |      | 4:50 |
.gitignore / secrets      |       |      |      |      | 16:27 |      |      |       |      |      |
undo (restore/diff)       |       |      |      |      | 22:40 |      |      |       |      |      |
gh CLI install + auth     |       |      |      |      | 2:33  | 0:39 |      | 3:17  |      |      |
Issues as agent tasks     |       |      |      |      |       | 3:00 | 2:16 | 2:56  | 0:40 | 0:38 |
@mention agent in GitHub  |       |      |      |      |       | 3:40 | 0:43 | 14:54 |      |      |
Auto PR review by agent   |       |      |      |      |       | 4:44 |      | 12:25 |      |      |
CI / tests gate merges    |       |      |      |      |       | 2:45 |      | 5:08  | 3:26 | 2:20 |
Browser testing (MCP)     |       |      |      |      |       |      | 1:10 | 6:06  |      | 2:41 |
MCP servers / plugins     |       |      |      |      |       |      | 1:10 | 3:30  | 3:14 | 0:38 |
Project instructions file |       |      |      |      |       |      | 3:45 |       |      | 3:11 | 0:52
Slash commands / skills   |       |      |      |      |       | 1:11 |      | 7:00  |      |      | 3:04
Custom agents             |       |      |      |      |       |      |      |       |      |      | 4:20
Parallel work (worktrees) |       |      |      |      |       |      |      | 16:25 | 1:03 |      |
Cost / billing caveats    | 0:38  | 0:30 |      |      |       | 2:17 |      | 15:09 | 6:02 |      |
* worktrees = branch per agent

## 2. The videos

GITHUB BASICS
el3F  Nathan Sebhastian, 10:13. All in the browser: repo, commit, branch, PR, merge. Cleanest 10-min intro.
a9u2  corbin, 10:29. Same ideas, explained by drawing; ends with git clone in VS Code/Cursor.
y-an  Tech With Diego, 7:37. Story-driven; the 8 git commands (init/status/add/commit/checkout -b/merge/remote/push/pull).
hwP7  Fireship, 1:57. Git in 100 seconds: commits, HEAD, branches, merge.
nFMG  Ryan & Matt, 30:21. BRIDGE: git setup on Windows, gh auth, then Claude Code runs git for you:
      init, commit, push, .gitignore for secrets, fetch/pull, restore, log, "summarize repo history", clone vs fork.

AGENT INSIDE GITHUB (Claude)
7pKN  Net Ninja, 5:47. /install-github-app -> 2 Actions: @claude on an issue makes a branch+fix; every PR gets an auto review. Full demo.
SJoL  This Week in AI, 4:22. Same setup, plus: claude.yml (on / allowed_tools / MCP), Playwright MCP for UI screenshots,
      paste-a-screenshot-and-@claude-fix-this, CLAUDE.md at repo root.

AGENT DRIVING GITHUB FROM TERMINAL (Claude)
FjHt  Greg Baugues, 18:40. The best workflow talk. Issues -> /process-issue slash command: plan (scratchpads, search old PRs)
      -> code -> test (suite + Puppeteer) -> commit + PR -> review (fresh Claude session) -> CI -> merge = deploy -> /clear, next issue.
      Lessons: small, specific issues matter most; you're responsible for what you merge;
      @claude in Actions is billed by API use, so use it for small fixes; worktrees felt clunky.

COPILOT (GitHub's own agent)
1GVB  GitHub, 6:58. Assign issues to Copilot -> draft PR it updates as it works, session log, MCP (Notion), runs linter; review by commenting.
onVn  GitHub, 5:20. End-to-end: Codespaces -> MCP triage the backlog -> hand one issue to the agent and code the other in agent mode
      (self-fixing tests, Playwright) -> instructions files -> AI-written commit/PR -> review the agent's PR locally.
-yKA  GitHub, 6:22. Copilot CLI: copilot-instructions.md (always on), *.instructions.md (by path),
      .github/skills (task how-tos), .github/agents (specialists with their own context).

## 3. How it fits together (the shared loop)

  ISSUE (well-scoped)  ->  AGENT plans + branches  ->  code + tests  ->  PULL REQUEST
        ^                                                              |
        |                                           CI + agent/human review
        +----------- next issue (clear context) <---- MERGE to main (= deploy)

  Context that steers the agent: CLAUDE.md / copilot-instructions.md, slash commands / skills, MCP tools.

## 4. Suggested order (~70 min, or ~35 min core)

  Core:  hwP7 (2) -> el3F (10) -> 7pKN (6) -> FjHt (19)
  Extra: y-an (CLI, 8) -> SJoL (4) -> 1GVB (7) -> -yKA (6); nFMG if you're on Windows/brand new to git.
  Skip if short on time: a9u2 (repeats el3F), onVn (mostly a promo for Copilot features).
