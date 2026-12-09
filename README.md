# Agents in CI

A standard workflow for putting AI coding agents (Claude Code, GitHub Copilot) into your GitHub CI,
plus the drop-in files to do it.

Video: (YouTube link added after upload)
AI agents: start with AGENTS.md.

## The rule
The agent is just another contributor. It works on a branch, opens a pull request, and passes the same
required CI and review as everyone else. Humans own the merge.

## What's here
| Path | What |
|---|---|
| PLAYBOOK.md | The full standard: foundation, loop, 3 CI layers, guardrails, rollout |
| AGENTS.md | Instructions for an AI agent pointed at this repo or the video |
| llms.txt | Short index for LLM tools |
| templates/ | CLAUDE.md, CI + agent workflows, PR/issue templates, /process-issue and /review-pr commands |
| skills/git-easy-mode/ | Agent skill: do git for people in plain language |
| video/ | Narration captions, chapters, thumbnail and the scripts that built the video |
| research/MAP.md | Which source video covers which topic, with timestamps |

## Quick start (in your repo)
1. Copy `templates/.github/workflows/ci.yml`, fill in your test/lint commands, protect `main`
   and mark the `test` check as required.
2. Copy `templates/CLAUDE.md` to your repo root and fill it in.
3. Copy the PR and issue templates.
4. In Claude Code run `/install-github-app` (adds the token secret), or copy the two `claude*.yml` workflows.
5. Copy `templates/.claude/commands/` for `/process-issue <n>` and `/review-pr <n>`.

The agent workflow YAML is a starting point. Check the current
[claude-code-action](https://github.com/anthropics/claude-code-action) docs for exact inputs.

## Sources
The playbook remixes ideas from these videos (transcripts not redistributed; watch them for the demos):
- How To Use GitHub For Beginners (In Just 10 Minutes), Nathan Sebhastian: https://youtu.be/el3Fk4wb3dU
- How To Use GitHub For Beginners, corbin: https://youtu.be/a9u2yZvsqHA
- Git and Github Explained in 7 Minutes, Tech With Diego: https://youtu.be/y-an0v208A0
- Git Explained in 100 Seconds, Fireship: https://youtu.be/hwP7WQkmECE
- Claude Code Tutorial #9 - Claude Code with GitHub, Net Ninja: https://youtu.be/7pKN_pjPW04
- How to Set Up Claude Code GitHub Integration, This Week in AI: https://youtu.be/SJoLSsxJCoY
- Claude Code + GitHub WORKFLOW for Complex Apps, Greg Baugues: https://youtu.be/FjHtZnjNEBU
- Claude Code + GitHub: Step by Step for Complete Beginners, Ryan & Matt Data Science: https://youtu.be/nFMGnHdpoXY
- How the GitHub Copilot coding agent works, GitHub: https://youtu.be/1GVBRhDI5No
- Demo: end-to-end agentic development with GitHub Copilot, GitHub: https://youtu.be/onVn-lnHZ9s
- How to use agents, skills, and instructions in Copilot CLI, GitHub: https://youtu.be/-yKALFS5ewY

Short ids in PLAYBOOK.md / MAP.md (e.g. FjHt @12:25) are the first 4 characters of these video ids.

## License
MIT
