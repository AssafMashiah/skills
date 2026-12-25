# Skills

[![Validate](https://github.com/AssafMashiah/skills/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/AssafMashiah/skills/actions/workflows/validate.yml)
[![skills.sh](https://skills.sh/b/AssafMashiah/skills)](https://skills.sh/AssafMashiah/skills)
[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-D97757)](#install-as-a-claude-code-plugin)
[![License: MIT](https://img.shields.io/github/license/AssafMashiah/skills)](LICENSE)

Skills for AI agents. A skill is a folder of instructions that an agent such as Claude reads when a task calls for it.

| Skill | What it does |
|---|---|
| [friday-product-manager](friday-product-manager/) | Runs a [Friday](https://friday.buildingis.art) workspace: plans sprints, creates and moves tasks, triages the backlog, writes one-pagers and keeps notebook pages in order. |

## Install

1. [Download this repository](https://github.com/AssafMashiah/skills/archive/refs/heads/main.zip) and unzip it.
2. Copy the `friday-product-manager` folder into `~/.claude/skills/` to have it everywhere, or into a project's `.claude/skills/` folder.

Or, with [skills](https://github.com/vercel-labs/skills), which also installs into other agents:

```bash
npx skills add AssafMashiah/skills
```

## Connect Friday

The skill works through Friday's MCP server, so you need a Friday account. In Claude Code:

```bash
claude mcp add --transport http friday https://mcp.buildingis.art
```

Then type `/mcp`, pick `friday`, choose **Authenticate** and approve. The steps for other apps are in Friday, under **Settings → Connectors**.

Try it: "What's on my plate in Friday?"

## Install as a Claude Code plugin

This way you can update with one command, and the Friday connection is set up for you:

```bash
claude plugin marketplace add AssafMashiah/skills
claude plugin install friday-product-manager@buildingisart
```

## Work with me

I'm Assaf Mashiah. I help founders and teams move to an AI way of working, with skills and agents built around how they run. [See how we can work together](https://www.buildingis.art/services).

## License

[MIT](LICENSE)
