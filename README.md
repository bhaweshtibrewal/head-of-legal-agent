<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Head of Legal Agent: Find out which rules of OpenAI, Claude or Gemini your product breaks today. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Head of Legal: understand the legal risk before you ship

AI legal operations agent: an AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>Find out which rules of OpenAI, Claude or Gemini your product breaks today.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.1" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/head-of-legal-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of provider_rules.py: a product on the free Gemini quota breaks two rules, each shown with its exact words and link." width="100%"></picture></p>

</div>

**Head of Legal Agent** is a free, open-source AI agent skill. It checks your product against the written terms of nine AI providers and shows the exact words of each rule you break. It also answers legal questions from quoted sources with options and a one-line risk, keeps legal pages true and logs every decision. Process only, not legal advice. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Options with their risk</h3>

<img align="right" src="assets/row-1.svg" alt="Options with their risk: quoted from the worked example" width="470">

You get the choices, one recommendation and what each can cost you.

<br clear="all">

<h3>It says what it could not check</h3>

<img align="right" src="assets/row-2.svg" alt="It says what it could not check: quoted from the worked example" width="470">

A rule it could not read is marked, not guessed. You also see what would change the advice.

<br clear="all">

<h3>Open-source licences, sorted by risk</h3>

<img align="right" src="assets/row-3.svg" alt="Open-source licences, sorted by risk: quoted from the worked example" width="470">

Each dependency gets a class, so you know which ones need a decision before you ship.

<br clear="all">

<h3>When the authorities write to you</h3>

<img align="right" src="assets/row-4.svg" alt="When the authorities write to you: quoted from the worked example" width="470">

A calm first 15 minutes: log it, find the deadline and check the sender is real.

<br clear="all">

**What it won't do:** marking up contracts (use the [Contracts Manager Agent](https://github.com/bhaweshtibrewal/contracts-manager-agent)) or running deadlines and evidence (use the [Compliance Manager Agent](https://github.com/bhaweshtibrewal/compliance-manager-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**You build on OpenAI, Claude or Gemini. Which of their rules do you break today?** You accepted them with the API key. Nine
providers are read for you, each rule with its exact sentence and link:

```text
$ python3 scripts/provider_rules.py check --uses gemini,openai --free gemini --eu-users yes --personal yes
STOP: your answers break these rules
  gemini: The free quota may not serve users in the EEA, Switzerland or the UK. Turn on billing first.
  gemini: No personal or confidential data through the free quota. People may read it.
```

Shortened. You also get what your pages must say, as ready text. Run it inside `skills/head-of-legal-agent/`. It does not see your
code, a signed contract or a law. Terms read on 31 December 2026; the script checks a saved page for changes.

The skill answers legal questions for a founder with no lawyer on staff. It:

1. Checks your product against the terms of nine AI providers: what stops you, what to do before launch, what to ask.
2. Gives six ready texts: AI notice, accuracy notice, privacy page, age, human review and the Llama credit.
3. Answers a question with the quoted source, two or three options, one pick and its risk.
4. Plans a change to a live legal page, with the notice your own page promises.
5. Classifies open-source licences before a release and says which page a feature touches.
6. Runs the first steps when police, a court or a regulator asks for data.
7. Keeps one line per decision.
8. **Self-setup.** It reads `.crew/profile.md` and `.crew/head-of-legal-agent.md` if they exist and asks at most 3 questions with defaults (never a secret, never over your edits).

**Not legal advice.** It gives process, checklists and first drafts. A qualified lawyer must review anything
binding before a human approves it.

The references folder holds the AI provider table, a licence guide, a checklist for authority requests, a release check, two
templates and a worked example.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/head-of-legal-agent
cd head-of-legal-agent/skills/head-of-legal-agent
python3 scripts/provider_rules.py check --uses gemini,openai --free gemini --eu-users yes --personal yes | head -12
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/head-of-legal-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add head-of-legal -- npx -y bhaweshtibrewal-crew --only head-of-legal-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste, before any question. Then the skill reads `.crew/profile.md` (shared by every crew
member) and `.crew/head-of-legal-agent.md` if they exist, asks at most 3 short questions with defaults and offers to save the
answers. Skip any question, or say "reconfigure" later. No secrets are stored.

## How it works

1. The skill is one folder: `skills/head-of-legal-agent/SKILL.md` plus 8 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one small Python script (standard library, no network): no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Back each legal point with a quote from the governing text itself: a statute, a regulator's rule or the contract the other side published. Give the link and the date you read it. If you could not read the source, mark the point `[verify]`.
- Company facts come from the product itself (code, settings, live pages), not from old drafts or memory.
- Give options, mark one as recommended and state its risk in one line. A human decides.
- Never call the company "compliant", "safe" or "lawyer approved". Say what was checked and by whom.
- Never send anything to an authority, a customer or a court. Draft it. A human sends it.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "We build on Gemini and OpenAI. Anything in their terms we break?"
- "Do we need to give customers notice before we move our database to another region?"
- "Which legal pages must change when we ship this feature?"
- "A government body emailed asking for a customer's data. What happens now?"
- "Run the weekly legal review."
- "Did any new rule land this month that affects us?"

## Example prompts

```text
We plan to move our database to a new cloud region next month. Do we owe customers notice first?
This release adds a new analytics vendor. Run the release legal check.
A police unit emailed asking for one customer's account data. Walk me through the intake.
We added a dependency under a network copyleft licence. Can we ship our hosted product with it?
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Head of Legal Agent is one folder in the open Agent Skills format (`skills/head-of-legal-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install head-of-legal-agent@bhaweshtibrewal` or copy `skills/head-of-legal-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/head-of-legal-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/head-of-legal-agent
mkdir -p ~/.agents/skills && cp -R head-of-legal-agent/skills/head-of-legal-agent ~/.agents/skills/
```

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Head of Legal Agent?

Head of Legal Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It checks your product against the written terms of nine AI providers and shows the exact words of each rule you break. It also answers legal questions from quoted sources with options and a one-line risk, keeps legal pages true and logs every decision. Process only, not legal advice.

### Is Head of Legal Agent a Claude skill?

Yes. Head of Legal Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Head of Legal Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Head of Legal Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/head-of-legal-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Head of Legal Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Head of Legal Agent installed?

Run `npx skills add bhaweshtibrewal/head-of-legal-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Head of Legal Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install head-of-legal-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/head-of-legal-agent
/plugin install head-of-legal-agent@head-of-legal-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/head-of-legal-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/head-of-legal-agent
cp -R head-of-legal-agent/skills/head-of-legal-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/head-of-legal-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/head-of-legal-agent/SKILL.md          the workflow (Agent Skills format)
skills/head-of-legal-agent/references/       tables, templates and checklists
skills/head-of-legal-agent/scripts/          the provider rules and the script that checks them
tests/                            plain-assert tests (python3 tests/run_all.py)
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/head-of-legal-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/head-of-legal-agent/issues/new?template=agent-got-it-wrong.yml&agent=Head%20of%20Legal%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/head-of-legal-agent/edit/main/skills/head-of-legal-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Head of Legal Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
