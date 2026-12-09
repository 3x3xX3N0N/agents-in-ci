# Scenes: (kind, title, body_lines, narration)
# kind: title | bullets | code | flow
SCENES = [
("title", "Coding Agents in CI", ["A standard workflow for GitHub + AI agents", "remixed from 11 tutorials"],
 "Coding agents can now write code, open pull requests, and review each other. The hard part is no longer getting an agent to write code. "
 "It is fitting that agent into a workflow you can trust. In this video, I'll remix eleven tutorials, from GitHub basics to Claude Code and Copilot, "
 "into one standard way to put coding agents into your continuous integration pipeline."),

("bullets", "The one rule", ["The agent is just another contributor.", "", "It works on a branch.", "It opens a pull request.",
  "CI and review decide if it merges.", "", "Nothing reaches main without passing", "the same checks a human would."],
 "Here's the whole idea in one sentence. Treat the agent as just another contributor. It works on its own branch, it opens a pull request, "
 "and your automated checks plus a review decide whether it merges. Nothing reaches the main branch without passing the same checks a human's code would. "
 "Everything else in this video is detail on top of that rule."),

("bullets", "Quick refresher: the GitHub basics", ["Repository  - the project folder, in the cloud", "Commit      - a save point you can return to",
  "Branch      - a parallel copy to experiment in", "Pull request - a proposal to merge a branch into main", "", "Agents use exactly these same building blocks."],
 "First, a quick refresher, because agents use the exact same building blocks you do. A repository is your project folder in the cloud. "
 "A commit is a save point you can go back to. A branch is a parallel copy where you can experiment without breaking main. "
 "And a pull request is a proposal to merge a branch back into main, where changes get reviewed before they land. "
 "Every beginner tutorial says the same thing: keep main working, and do new work on branches. With agents, that advice becomes a hard rule."),

("bullets", "Step 1: Set up the repo foundation", ["1. Protect main: PRs required, checks required", "2. Tests + linter run on every PR",
  "3. Secrets in .gitignore and GitHub Secrets", "4. Agent instructions file at the repo root", "", "Do this before any agent writes a feature."],
 "Step one is the foundation, and you do it once, before any agent work. Protect the main branch, so every change needs a pull request and passing checks. "
 "Get a test suite and a linter running automatically on every pull request. One developer in these tutorials made this his very first issue, "
 "before a single feature, because tests are what let you trust code you didn't write. "
 "Keep secrets out of the repo with a gitignore file, and store real keys in GitHub Secrets. "
 "And add an instructions file for the agent at the top of the repo."),

("code", "The instructions file", ["# CLAUDE.md  (or .github/copilot-instructions.md)", "", "## Project", "Rails app for ... (one paragraph)", "",
  "## Commands", "bin/setup        # install", "bin/rails test   # run tests", "bin/rubocop      # lint", "", "## Rules",
  "- Always add tests for new behaviour", "- Never commit to main", "- Small commits, clear messages"],
 "This file is the agent's onboarding document. For Claude it's called CLAUDE dot M D. For Copilot it's copilot-instructions dot M D. "
 "It says what the project is, how to install, test, and lint, and the rules you care about. The agent reads it every time it runs, "
 "so the better this file is, the better every result is. Copilot can even generate a first draft with the slash init command, "
 "and you can add narrower instruction files that only apply to certain folders, like tests or API routes."),

("flow", "Step 2: The loop", ["ISSUE", "BRANCH + PLAN", "CODE + TEST", "PULL REQUEST", "CI + REVIEW", "MERGE = DEPLOY", "CLEAR CONTEXT"],
 "Step two is the loop every task goes through. An issue goes in. The agent makes a branch and writes a plan. It writes the code and runs the tests. "
 "It opens a pull request. Your checks and a reviewer look at it. It merges, and in many setups, merging to main is deploying. "
 "Then you clear the agent's context and start the next issue fresh. If this looks familiar, it should. It's plain old GitHub flow. "
 "It worked for small human teams, and it turns out it works just as well for a team of one human and one agent."),

("bullets", "The issue is your biggest lever", ["Small. Specific. Atomic.", "", "- Goal and acceptance criteria", "- Files or areas involved",
  "- What is out of scope", "- Links to specs (reachable via MCP)", "", "Vague issue in -> vague pull request out."],
 "Of everything in the loop, the issue matters most. The clearest lesson from the longest workflow video was this: "
 "the more granular and specific the issues got, the better the results. He had false starts where he threw the project away and went back to rewrite the issues. "
 "His job turned into writing specs and reviewing code, more like an engineering manager. "
 "So give each issue a goal, acceptance criteria, the files involved, and what's out of scope. If a spec lives somewhere else, like Notion, "
 "the agent can fetch it through an MCP server, as GitHub's own demo showed."),

("bullets", "The agent tests its own work", ["Run the test suite, fix its own failures", "Check UI changes in a real browser",
  "  (Playwright or Puppeteer MCP)", "Attach screenshots to the pull request", "", "You should get a PR that already passes."],
 "Before it opens a pull request, the agent should test its own work. In the Copilot demo, the agent ran the tests, read the errors, fixed its own bugs, "
 "and even installed a missing dependency, until everything passed. For anything visual, give it a browser through a Playwright or Puppeteer MCP server, "
 "so it can click through the app and attach screenshots. The goal is that when a pull request shows up for review, it's not half baked. It already passes."),

("bullets", "Step 3: Wire it into CI, in three layers", ["Layer A  Normal CI         required, blocks merge", "Layer B  Agent review      advisory comments",
  "Layer C  Agent worker      triggered by @claude", "", "Agent PRs go through Layer A like everyone else."],
 "Step three is wiring all of this into CI, and I find it easiest to think in three layers. Layer A is your normal CI: tests, lint, and build, "
 "and it's required. It blocks merging. Layer B is an agent that reviews every pull request and leaves comments. It's advisory. "
 "Layer C is an agent worker that does tasks when you tag it. The key point is that agent pull requests go through layer A exactly like everyone else's."),

("code", "Layer A: normal CI (required)", [".github/workflows/ci.yml", "", "on: [pull_request, push]", "jobs:", "  test:", "    runs-on: ubuntu-latest",
  "    steps:", "      - uses: actions/checkout@v4", "      - run: ./bin/setup", "      - run: ./bin/lint", "      - run: ./bin/test", "",
  "Then: branch protection -> require 'test' to pass"],
 "Layer A is a plain GitHub Actions workflow. On every pull request and push, check out the code, install, lint, and test. "
 "Then in your branch protection settings, mark this check as required. That one setting is what turns good intentions into a rule. "
 "No green check, no merge, no matter who or what wrote the code."),

("code", "Layer B: agent reviews every PR", [".github/workflows/claude-review.yml", "", "on:", "  pull_request:", "    types: [opened, synchronize]",
  "permissions:", "  contents: read", "  pull-requests: write", "steps:", "  - uses: actions/checkout@v4", "  - uses: anthropics/claude-code-action@v1",
  "    with:", "      prompt: Review this PR for bugs, security,", "              tests, and CLAUDE.md rules."],
 "Layer B adds an automatic reviewer. With Claude Code, you run the slash install GitHub app command. It installs the app on the repos you pick, "
 "stores the token as a secret, and opens a pull request that adds two workflows. One of them reviews every new pull request and comments on code quality, "
 "bugs, performance, and security. Notice the permissions: it can read the code and write comments, nothing more. Check the action's current docs for exact input names before you copy this."),

("code", "Layer C: the @claude worker", [".github/workflows/claude.yml", "", "on: issue_comment, issues, pull_request_review_comment",
  "if: contains(comment.body, '@claude')", "permissions:", "  contents: write", "  pull-requests: write", "  issues: write", "",
  "In the issue:", "  \"@claude the navbar title doesn't link home. Fix it.\"", "  -> branch, fix, PR link, then Layer B reviews it"],
 "Layer C is the worker. Tag at-claude in an issue or a pull request comment, and it spins up on a GitHub runner, pulls the code, makes a to-do list, "
 "fixes the problem on a new branch, and gives you a pull request. In one demo, the issue was simply that the site title didn't link to the homepage. "
 "Claude fixed it, the reviewer approved it, and it merged in a few minutes. You can paste a screenshot of a broken UI and say fix this. "
 "Copilot works the same way: you assign the issue to Copilot, and it opens a draft pull request that it updates as it goes."),

("bullets", "Review: fresh eyes, human merge", ["Second agent review in a FRESH session", "  (not the one that wrote the code)",
  "Human approves the merge", "", "\"You've always been responsible for what you merge.\"", "   - quoted in the Claude Code + GitHub workflow video"],
 "Now the review. If an agent reviews code, run it in a fresh session, not the same one that wrote the code, so it isn't biased by its own reasoning. "
 "One creator asks it to review in the style of a favourite author on maintainable code, and it finds things both he and the first pass missed. "
 "But the final merge is a human decision. As one essay quoted in these videos puts it, you've always been responsible for what you merge. "
 "An agent's approval is advice, not a pass."),

("bullets", "Guardrails", ["Install the app on selected repos only", "Minimum permissions per workflow", "Only collaborators can trigger @claude",
  "No production secrets for agents", "Watch cost: Actions are billed per token", "Parallel agents only on separate files"],
 "A few guardrails make this safe. Install the agent app only on the repos that need it. Give each workflow the minimum permissions. "
 "Only let collaborators trigger the agent, so a stranger can't run code or spend your budget by commenting. Don't give agents production secrets. "
 "Watch the cost: one creator was on a subscription plan and still got a fifty dollar API bill, because the GitHub Actions usage was billed separately. "
 "His advice was to use the in-GitHub agent for small fixes and reviews, and do big features in the terminal. "
 "And if you run several agents at once, give them tasks that don't touch the same files, or you'll spend your time fixing merge conflicts."),

("bullets", "Make the workflow repeatable", ["Slash commands / skills = saved prompts", "  /process-issue 42  -> plan, code, test, PR",
  "  /review-pr 57      -> fresh-context review", "Templates: PR template, issue template", "Custom agents for big jobs (accessibility, SEO)"],
 "To make it standard, save the workflow itself. In Claude Code, a slash command is a saved prompt template. A process-issue command can say: "
 "read the issue, look at earlier pull requests, plan in small tasks, write the code, run the tests, then open a pull request. "
 "Copilot calls these skills, and also supports custom agents for bigger specialised jobs like an accessibility review. "
 "Add a pull request template and an issue template, so every agent and every human fills in the same fields."),

("code", "The standard files", ["CLAUDE.md / copilot-instructions.md   context", ".github/workflows/ci.yml              Layer A",
  ".github/workflows/claude-review.yml   Layer B", ".github/workflows/claude.yml          Layer C", ".github/pull_request_template.md",
  ".github/ISSUE_TEMPLATE/task.md", ".claude/commands/process-issue.md", ".claude/commands/review-pr.md", ".gitignore"],
 "Here's the full checklist of files. An instructions file. Three workflows, one for each layer. A pull request template and an issue template. "
 "Two saved commands, one to process an issue and one to review a pull request. And a gitignore that keeps secrets out. That's the whole standard."),

("flow", "Rollout order", ["1. CI + branch protection", "2. Instructions + templates", "3. Agent review (advisory)",
  "4. @claude on small issues", "5. Bigger work via /process-issue", "6. Measure and tighten"],
 "Don't turn it all on at once. Roll it out in order. First, CI and branch protection. Second, the instructions file and templates. "
 "Third, the agent reviewer, as advice only. Fourth, let the agent take small issues. Fifth, bigger work through your saved process command. "
 "And sixth, measure: how many agent pull requests merge without rework, how often CI fails, and what each merged pull request costs. "
 "Then tighten your issues and instructions based on what you see."),

("title", "Recap", ["Agent = contributor. Branch, PR, CI, review.", "Good issues in, good PRs out.", "Humans own the merge."],
 "So, to recap. The agent is a contributor, not an exception. It works on a branch, opens a pull request, and passes the same CI as everyone else. "
 "Good issues in, good pull requests out. And humans own the merge. Set up the foundation once, and every agent you add later just plugs into it. Thanks for watching."),
]
