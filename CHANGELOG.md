# Changelog

All notable changes to Head of legal are listed here. Versions follow semantic versioning.

## v0.5.3

- Fixed: `provider_rules.py verify` on a page saved as HTML said "NOT FOUND" for a sentence with an apostrophe or a hard space, although it was there.

## v0.5.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.1

- The page has a new title: "Head of Legal: understand the legal risk before you ship". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New: `scripts/provider_rules.py` checks your product against the terms of nine AI providers (OpenAI, Anthropic, Gemini, Mistral,
  DeepSeek, OpenRouter, Groq, ElevenLabs and Llama). It names what you break today, what your pages must say and what it still has
  to ask. 42 rules, each with the exact sentence and link, read on 31 December 2026.
- New: the same script tells you whether each quoted sentence is still in the page, from a copy you save. Tests included.
- New: `references/ai-provider-rules.md` with the table and six ready texts.
- Fixed: the AGPL row left out that the network duty is about a version you modified. It now quotes section 13.
- Changed: a founder with no lawyer is the default. `SKILL.md` is half as long and gives a first result before it asks anything.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The skill description uses more of the words people say for this job, so an agent finds it for an everyday request.
- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `head-of-legal-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
