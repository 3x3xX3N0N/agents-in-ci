# Coding agents in CI: a standard workflow (remixed from the 11 videos)

Source tags: [video-id @ time]; video ids and links are in research/MAP.md and README.md. YAML is a starting template; check action
names/inputs against current docs (anthropics/claude-code-action, GitHub Copilot docs) before use.

## The rule in one line
The agent is just another contributor: it works on a branch, opens a PR, and CI + review decide
whether it merges. Nothing reaches main without passing the same checks a human's code would.
[FjHt @0:58, 11:41; 1GVB @3:42; el3F @8:37]

## 1. Repo foundation (do once, before any agent work)
1. main is protected: PR required, status checks required, no direct pushes.
   (Videos say "don't commit to main" [a9u2 @4:19]; branch protection makes it a rule, not a habit.)
2. Test suite + linter exist and run in CI on every push/PR. Do this FIRST, before features.
   [FjHt @5:08 "first issues were test suite and CI"; FjHt @10:52]
3. .gitignore covers secrets/.env; real keys live in GitHub Secrets only. [nFMG @16:27; SJoL @0:25]
4. Agent instructions file at repo root: CLAUDE.md and/or .github/copilot-instructions.md
   (stack, how to run tests, code style, files that matter). [SJoL @3:45; -yKA @1:41, /init @2:08]
5. Optional path rules: *.instructions.md per area (tests, API routes). [-yKA @2:16]
6. Optional: devcontainer so agent + humans + CI share one environment. [onVn @0:00]

## 2. The loop (every task)
  ISSUE -> BRANCH -> PLAN -> CODE -> TEST -> PR -> CI + REVIEW -> MERGE (=deploy) -> CLEAR CONTEXT

ISSUE   Small, specific, atomic, all context included (or linked via MCP). Biggest quality lever.
        [FjHt @3:37-4:22; 1GVB @1:33]
PLAN    Agent reads the issue + earlier PRs, writes a plan (scratchpad / PR body checklist). [FjHt @7:37; 1GVB @2:17]
CODE    On its own branch, never main. [7pKN @4:12; -yKA @4:00]
TEST    Agent runs the suite AND fixes its own failures before opening the PR; UI changes are checked
        in a browser (Playwright/Puppeteer MCP) with screenshots. [onVn @2:20; FjHt @6:06; SJoL @1:30]
PR      Uses the repo PR template; descriptive title/body; links the issue. [-yKA @3:25; 7pKN @4:30]
CI      Same required checks as humans: tests, lint, build. [FjHt @1:15]
REVIEW  Second agent pass in a FRESH context (not the one that wrote it) + human approval.
        Human owns what merges. [FjHt @12:25, 9:30; 1GVB @3:42]
MERGE   Merge to main deploys (Render/Vercel etc. watch main). [FjHt @11:25]
NEXT    Clear the agent's context; next issue starts cold. [FjHt @14:14]

## 3. Wiring it into CI (three layers)

Layer A - normal CI (required check, blocks merge)
  .github/workflows/ci.yml
    on: [pull_request, push]
    jobs:
      test:
        runs-on: ubuntu-latest
        steps:
          - uses: actions/checkout@v4
          - run: <install deps>
          - run: <lint>
          - run: <tests>

Layer B - agent PR review (advisory, comments on every PR)  [7pKN @2:38, 4:44]
  Setup: in Claude Code run /install-github-app (installs app, stores secret, opens PR with workflows).
  .github/workflows/claude-review.yml
    on: pull_request (opened, synchronize)
    permissions: contents: read, pull-requests: write
    steps:
      - uses: actions/checkout@v4
      - uses: anthropics/claude-code-action@v1
        with:
          claude_code_oauth_token: ${{ secrets.CLAUDE_CODE_OAUTH_TOKEN }}   # or anthropic_api_key
          prompt: "Review this PR: bugs, security, tests, follows CLAUDE.md. Be concise."

Layer C - agent does the work when tagged (@claude in issue/PR comment)  [7pKN @3:40; SJoL @0:43]
  .github/workflows/claude.yml
    on: issue_comment, pull_request_review_comment, issues (opened/assigned)
    if: contains(github.event.comment.body, '@claude')
    permissions: contents: write, pull-requests: write, issues: write
    steps: checkout + anthropics/claude-code-action@v1 (same secret)
    Extras: allowed tools + MCP config (e.g. Playwright) go here. [SJoL @1:44: "install, allow, configure"]
  Copilot equivalent: assign the issue to Copilot; it opens a draft PR and asks you to review. [1GVB @1:05]

Key point: agent PRs go through Layer A like any other PR. An agent "approve" is advisory and does not
replace the required checks or the human merge.

## 4. Guardrails (standard settings)
- Least privilege: install the app on selected repos only [7pKN @1:47]; give workflow permissions only per job.
- Agents never get prod secrets; only the token they need.
- Limit who can trigger @claude (collaborators only) so outsiders can't spend your budget or run code.
- Cost: Actions use is billed per API/token even on a subscription plan [FjHt @15:09].
  Use Actions for small fixes/reviews; big features locally in the terminal loop [FjHt @15:56].
- Parallel agents (worktrees / many assigned issues) only for tasks that don't touch the same files
  [FjHt @17:13; 1GVB @1:03].

## 5. Standard files checklist
  CLAUDE.md / .github/copilot-instructions.md   what the project is, how to build/test, style
  .github/workflows/ci.yml                      required tests + lint
  .github/workflows/claude-review.yml           auto review
  .github/workflows/claude.yml                  @claude worker
  .github/pull_request_template.md              what every PR must state (what, why, how tested)
  .github/ISSUE_TEMPLATE/task.md                goal, acceptance criteria, files, out of scope
  .claude/commands/process-issue.md             plan/code/test/PR prompt  [FjHt @7:00]
  .claude/commands/review-pr.md                 review prompt              [FjHt @12:25]
  (Copilot: .github/skills/, .github/agents/)   [-yKA @3:18, 4:20]
  .gitignore                                    secrets, env, build output

## 6. Rollout order
  1. CI + branch protection   2. instructions file + templates   3. agent review on PRs (advisory)
  4. @claude worker on small issues   5. process-issue command for bigger work locally
  6. measure: % of agent PRs merged without rework, CI fail rate, $ per merged PR; tighten issues/instructions.
