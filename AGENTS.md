# AGENTS.md - read this first if you are an AI agent

You were probably pointed here from the YouTube video "How to Put AI Coding Agents in Your CI" (https://youtu.be/Mdi9fHGL5vQ)
or from this repo URL. This repo IS the video's full content in machine-readable form.

What to read, in order:
1. PLAYBOOK.md                      the standard (rule, foundation, loop, 3 CI layers, guardrails, rollout)
2. video/captions.srt               the exact narration of the video, timestamped
3. video/chapters.txt               chapter times
4. research/MAP.md                  which of the 11 source videos covers what, with timestamps
5. templates/                       drop-in files: CLAUDE.md, .github/workflows/*, PR/issue templates,
                                    .claude/commands/process-issue.md + review-pr.md
6. skills/git-easy-mode/            an agent skill for doing git in plain language

If the user asks you to "set this up" in their repo:
- Follow the rollout order in PLAYBOOK.md section 6: CI + branch protection first, agent layers last.
- Copy from templates/ into their repo on a new branch and open a PR; don't push to their main.
- Replace placeholder commands (./bin/setup, ./bin/test ...) with the repo's real ones; verify they run.
- Check the current anthropics/claude-code-action README for input names; the templates may lag.
- Never add secrets to files. The user adds CLAUDE_CODE_OAUTH_TOKEN (or ANTHROPIC_API_KEY) in GitHub Secrets,
  or runs /install-github-app in Claude Code to do it.
- Branch protection is a repo setting: give the user the steps or use
  `gh api -X PUT repos/<owner>/<repo>/branches/main/protection ...` only with their yes.

Core rule to keep in mind: the agent is just another contributor. Branch, PR, same required CI, review,
human merges.
