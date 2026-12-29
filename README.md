# Skills

[![Validate](https://github.com/AssafMashiah/skills/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/AssafMashiah/skills/actions/workflows/validate.yml)
[![skills.sh](https://skills.sh/b/AssafMashiah/skills)](https://skills.sh/AssafMashiah/skills)
[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-D97757)](#install-as-a-claude-code-plugin)
[![License: MIT](https://img.shields.io/github/license/AssafMashiah/skills)](LICENSE)

Skills for AI agents. A skill is a folder of instructions that an agent such as Claude reads when a task calls for it.

### Find the customer and the market

| Skill | What it does |
|---|---|
| [startup-project-coach](buildingisart-playbook/skills/startup-project-coach/) | Coaches a student or founder team from a first need to the final presentation, and asks for real interviews before solutions. |
| [discovery-sprint](buildingisart-playbook/skills/discovery-sprint/) | Ten customer interviews in two weeks, ending in a one-page "What we heard" memo. |
| [competitor-finder](buildingisart-playbook/skills/competitor-finder/) | Finds real competitors with live research, dated sources and a check that each one is still active. |
| [lean-canvas](buildingisart-playbook/skills/lean-canvas/) | Fills in a Lean Canvas, marks what is proven and what is a guess, and tests the riskiest guess. |
| [red-team](buildingisart-playbook/skills/red-team/) | Attacks an idea or pitch like a skeptical investor and shows which claims hold it up. |
| [mvp-cut](buildingisart-playbook/skills/mvp-cut/) | Cuts a roadmap down to a six-week MVP that teaches one thing. |
| [investor-teardown](buildingisart-playbook/skills/investor-teardown/) | Rebuilds a pitch deck around one sentence, and finds the weakest and the missing slide. |

### Win customers

| Skill | What it does |
|---|---|
| [gtm-planner](buildingisart-playbook/skills/gtm-planner/) | A 90-day go-to-market plan with one segment, one motion, and a check that the team has the hours. |
| [motion-picker](buildingisart-playbook/skills/motion-picker/) | Chooses one main way to win customers for the next 90 days. |
| [channel-test-sprint](buildingisart-playbook/skills/channel-test-sprint/) | Tests three marketing channels in four weeks against a pass mark set in advance. |
| [marketing-rhythm](buildingisart-playbook/skills/marketing-rhythm/) | One goal, named owners and one weekly meeting for a small marketing team. |
| [humanizer](buildingisart-playbook/skills/humanizer/) | Edits English or Hebrew text to sound like its writer, without changing the facts. |

### Run the numbers

| Skill | What it does |
|---|---|
| [runway-map](buildingisart-playbook/skills/runway-map/) | A 13-week cash forecast in three versions, with the last week you can still act. |
| [unit-economics](buildingisart-playbook/skills/unit-economics/) | Grow, fix or stop, for each customer type. |
| [pricing-reset](buildingisart-playbook/skills/pricing-reset/) | Sets a price from customer value and tests it on the next ten deals. |
| [monthly-numbers](buildingisart-playbook/skills/monthly-numbers/) | Turns the monthly accounts into one page and one decision. |

### Run the company

| Skill | What it does |
|---|---|
| [founder-os](buildingisart-playbook/skills/founder-os/) | A two-hour weekly rhythm and a decision log for a small founding team. |
| [company-scorecard](buildingisart-playbook/skills/company-scorecard/) | Up to eight weekly numbers, each with an owner and a trigger. |
| [founder-handover](buildingisart-playbook/skills/founder-handover/) | Moves work off the founder, one task and one guide at a time. |
| [hire-automate-outsource](buildingisart-playbook/skills/hire-automate-outsource/) | Finds the right fix for overloaded work before opening a new role. |

### Run the project

| Skill | What it does |
|---|---|
| [friday-product-manager](friday-product-manager/) | Runs a [Friday](https://friday.buildingis.art) workspace: plans sprints, creates and moves tasks, triages the backlog, writes one-pagers and keeps notebook pages in order. |

### Write the code

| Skill | What it does |
|---|---|
| [karpathy-guidelines](karpathy-guidelines/) | Keeps a coding agent from guessing, overbuilding and touching code it shouldn't. |

## Install

1. [Download this repository](https://github.com/AssafMashiah/skills/archive/refs/heads/main.zip) and unzip it.
2. Copy the folders of the skills you want (the founder skills are in `buildingisart-playbook/skills`) into `~/.claude/skills/` to have them everywhere, or into a project's `.claude/skills/` folder.

Or, with [skills](https://github.com/vercel-labs/skills), which also installs into other agents:

```bash
npx skills add AssafMashiah/skills
```

In the Claude app, zip one skill folder and upload it. [Claude's help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude) shows where.

## Use them

Ask in your own words, and the agent picks the skill. If you don't have everything in the last column, start anyway: the skill asks for what is missing, or works with a guess and marks it.

| Skill | Say something like | Bring |
|---|---|---|
| startup-project-coach | "We have a startup project. Where do we begin?" | What you noticed, and interview notes if you have them |
| discovery-sprint | "Prepare ten customer interviews for my idea." | The idea, and interview notes if you have them |
| competitor-finder | "Who are my competitors? Here is my site." | Your site or a description, and your market |
| lean-canvas | "Make a lean canvas for this idea." | The idea in a few sentences |
| red-team | "Red team this pitch." | The pitch, deck or plan |
| mvp-cut | "Cut this roadmap to a six-week MVP." | The feature list or roadmap |
| investor-teardown | "Take my deck apart." | The deck |
| gtm-planner | "Build a 90-day go-to-market plan." | Price, customers so far, team hours, budget |
| motion-picker | "How should we win our next customers?" | Your last ten customers and how they found you |
| channel-test-sprint | "Plan a four-week test of three channels." | Customer, offer, budget and hours |
| marketing-rhythm | "Organize our small marketing team." | The team, the revenue goal and who sells |
| humanizer | "Make this post sound like me." | The text, and something you wrote yourself |
| runway-map | "How long does our cash last?" | Bank balance, expected income and costs with dates |
| unit-economics | "Do we make money on each customer?" | Sales cost, customers won, price, cost to serve, churn |
| pricing-reset | "Should we raise our price?" | Price, customer, and what they pay today without you |
| monthly-numbers | "Put this month on one page." | This month, last month and the plan |
| founder-os | "Set up a weekly routine for our team." | A description of your current week |
| company-scorecard | "Which numbers should we track?" | The yearly goal, the team, what you track now |
| founder-handover | "I do everything myself. What do I hand over first?" | Last week's tasks with rough times |
| hire-automate-outsource | "Should we hire for this?" | The tasks, hours a week and budget |
| friday-product-manager | "What's on my plate in Friday?" | A connected Friday account |
| karpathy-guidelines | "Fix this bug and keep the diff small." | The code, and how to run its tests |

`runway-map` and `unit-economics` come with an example file in their `assets` folder.

## Connect Friday

The skill works through Friday's MCP server, so you need a Friday account. In Claude Code:

```bash
claude mcp add --transport http friday https://mcp.buildingis.art
```

Then type `/mcp`, pick `friday`, choose **Authenticate** and approve. The steps for other apps are in Friday, under **Settings → Connectors**.

Try it: "What's on my plate in Friday?"

## Install as a Claude Code plugin

Add the marketplace once, then install the plugins you want:

```bash
claude plugin marketplace add AssafMashiah/skills
claude plugin install buildingisart-playbook@buildingisart
claude plugin install friday-product-manager@buildingisart
claude plugin install karpathy-guidelines@buildingisart
```

`buildingisart-playbook` holds the 20 skills for founders. It was called `founder-skills` for its first day. `friday-product-manager` also sets up the Friday connection for you. `karpathy-guidelines` is for writing code.

## Work with me

I'm Assaf Mashiah. I help founders and teams move to an AI way of working, with skills and agents built around how they run. [See how we can work together](https://www.buildingis.art/services).

## License

[MIT](LICENSE)

## Credits

The founder skills come from the [playbook on buildingis.art](https://www.buildingis.art/projects). `karpathy-guidelines` is adapted from [andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) by forrestchang (MIT), based on a post by Andrej Karpathy, who did not write or endorse it.

These helped shape the other skills, and no text is copied from them:

- [Lean Canvas](https://leanspark.ai/learn/what-is-lean-canvas) by Ash Maurya, adapted from the Business Model Canvas by Strategyzer. The layout that `lean-canvas` describes for a printed page is licensed under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), not MIT.
- [Business Model Canvas](https://www.strategyzer.com/library/the-business-model-canvas) by Strategyzer, used by `startup-project-coach` along with the Lean Canvas
- [humanizer](https://github.com/blader/humanizer) by Siqi Chen
- [pm-skills](https://github.com/phuryn/pm-skills) by Paweł Huryn and [pm-skills](https://github.com/product-on-purpose/pm-skills) by product-on-purpose
- [pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) by Mohit Aggarwal
- [knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) by Anthropic
