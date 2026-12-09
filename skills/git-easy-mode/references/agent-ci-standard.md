# Agents in CI: the standard (short form)

Full playbook, sources and explainer video: this repo (PLAYBOOK.md, research/MAP.md, video/).

Rule: the agent is a contributor. Branch -> PR -> same required CI -> review -> human merges.

Foundation: protect main (PR + required checks); tests + lint in CI first; secrets in .gitignore and
GitHub Secrets; CLAUDE.md or .github/copilot-instructions.md at the root.

Loop: small specific issue -> agent branches + plans -> code + runs tests (browser MCP for UI) -> PR from
template -> CI + fresh-session agent review + human approval -> merge (= deploy) -> clear context.

CI layers:
- A ci.yml: tests/lint/build, required by branch protection.
- B agent review on pull_request (contents: read, pull-requests: write), advisory only.
- C @claude worker on issue/PR comments (contents/pull-requests/issues: write); collaborators only.
  Setup: `/install-github-app` in Claude Code. Check anthropics/claude-code-action README for current inputs.

Guardrails: app on selected repos only; least permissions; no prod secrets; Actions usage is billed per API
token even on subscription plans, so keep it to small fixes/reviews; parallel agents only on disjoint files.

Rollout: CI + protection -> instructions + templates -> advisory review -> @claude on small issues ->
/process-issue for bigger work -> measure (merge-without-rework %, CI fail rate, $ per merged PR).
