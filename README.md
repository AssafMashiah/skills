# Skills for founders and small teams

[![Validate](https://github.com/AssafMashiah/skills/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/AssafMashiah/skills/actions/workflows/validate.yml)
[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-D97757)](#claude-code)
[![License: MIT](https://img.shields.io/github/license/AssafMashiah/skills)](LICENSE)

Free skills that teach an AI agent to do a founder's job properly, from the first customer interview to the cash forecast. A skill is a folder of instructions that an agent such as Claude reads when a task calls for it. You ask in your own words, and the agent picks the skill.

[Install](#install) · [Where to start](#where-to-start) · [All skills](#all-skills) · [Work with me](#work-with-me) · [Projects](#projects)

**Studying at Reichman University?** Start with the [student page](runi/).

## Install

### Claude Code

```bash
claude plugin marketplace add AssafMashiah/skills
claude plugin install buildingisart-playbook@buildingisart
```

That gives you the 20 founder skills. If you use [Friday](https://friday.buildingis.art) for project management, add its skill too. It also sets up the connection:

```bash
claude plugin install friday-product-manager@buildingisart
```

### Claude, ChatGPT and Gemini apps

Download the zip of the skill you want from the [latest release](https://github.com/AssafMashiah/skills/releases/latest), then add it in your app:

| App | How to add it |
| --- | --- |
| Claude | Upload the zip. [Claude's help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude) shows where. |
| ChatGPT | Open **Plugins**, then **Skills**, and choose **Add**, then **Upload from your computer**. [ChatGPT's help page](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) lists the plans that have skills. |
| Gemini | Unzip it. On the [Gemini](https://gemini.google.com) website open **Skills**, choose **Create**, then **Upload**, and pick the folder. [Gemini's help page](https://support.google.com/gemini/answer/17094296) has the details. |

### OpenAI Codex

```bash
codex plugin marketplace add AssafMashiah/skills
codex plugin add buildingisart-playbook@buildingisart
```

### Google Antigravity and Gemini CLI

```bash
npx skills add AssafMashiah/skills/buildingisart-playbook --skill '*' --agent antigravity-cli --global
```

For Gemini CLI:

```bash
gemini skills install https://github.com/AssafMashiah/skills.git --path buildingisart-playbook/skills
```

### MiniMax Code

```bash
npx skills add AssafMashiah/skills/buildingisart-playbook --skill '*' --agent minimax-code --global
```

### Other agents

The [skills](https://github.com/vercel-labs/skills) installer asks which skills you want and which agent to add them to:

```bash
npx skills add AssafMashiah/skills
```

To install by hand, copy a skill's folder into your agent's skills folder. Many agents read `~/.agents/skills/`.

## Where to start

| Your situation | Start with | Then |
| --- | --- | --- |
| We have a course project or a first idea | [startup-project-coach](buildingisart-playbook/skills/startup-project-coach/) | It guides you through every stage |
| I need to know if the problem is real | [discovery-sprint](buildingisart-playbook/skills/discovery-sprint/) | [lean-canvas](buildingisart-playbook/skills/lean-canvas/) |
| We are building too much | [mvp-cut](buildingisart-playbook/skills/mvp-cut/) | [red-team](buildingisart-playbook/skills/red-team/) |
| We have a product and few customers | [motion-picker](buildingisart-playbook/skills/motion-picker/) | [gtm-planner](buildingisart-playbook/skills/gtm-planner/) |
| I'm worried about cash | [runway-map](buildingisart-playbook/skills/runway-map/) | [unit-economics](buildingisart-playbook/skills/unit-economics/) |
| I'm about to raise money | [red-team](buildingisart-playbook/skills/red-team/) | [investor-teardown](buildingisart-playbook/skills/investor-teardown/) |
| Everything goes through me | [founder-handover](buildingisart-playbook/skills/founder-handover/) | [founder-os](buildingisart-playbook/skills/founder-os/) |

New here? Install the playbook and paste this:

```text
We have a startup project. Where do we begin?
```

## All skills

Start even if you are missing something in the last column. The skill asks for it, or works with a guess and marks it.

### Find the customer and the market

| Skill | What it does | Say something like | Bring |
| --- | --- | --- | --- |
| [startup-project-coach](buildingisart-playbook/skills/startup-project-coach/) | Coaches a student or founder team from a first need to the final presentation, and asks for real interviews before solutions. | "We have a startup project. Where do we begin?" | What you noticed, and interview notes if you have them |
| [discovery-sprint](buildingisart-playbook/skills/discovery-sprint/) | Ten customer interviews in two weeks, ending in a one-page "What we heard" memo. | "Prepare ten customer interviews for my idea." | The idea, and interview notes if you have them |
| [competitor-finder](buildingisart-playbook/skills/competitor-finder/) | Finds real competitors with live research, dated sources and a check that each one is still active. | "Who are my competitors? Here is my site." | Your site or a description, and your market |
| [lean-canvas](buildingisart-playbook/skills/lean-canvas/) | Fills in a Lean Canvas, marks what is proven and what is a guess, and tests the riskiest guess. | "Make a lean canvas for this idea." | The idea in a few sentences |
| [red-team](buildingisart-playbook/skills/red-team/) | Attacks an idea or pitch like a skeptical investor and shows which claims hold it up. | "Red team this pitch." | The pitch, deck or plan |
| [mvp-cut](buildingisart-playbook/skills/mvp-cut/) | Cuts a roadmap down to a six-week MVP that teaches one thing. | "Cut this roadmap to a six-week MVP." | The feature list or roadmap |
| [investor-teardown](buildingisart-playbook/skills/investor-teardown/) | Rebuilds a pitch deck around one sentence, and finds the weakest and the missing slide. | "Take my deck apart." | The deck |

### Win customers

| Skill | What it does | Say something like | Bring |
| --- | --- | --- | --- |
| [gtm-planner](buildingisart-playbook/skills/gtm-planner/) | A 90-day go-to-market plan with one segment, one motion, and a check that the team has the hours. | "Build a 90-day go-to-market plan." | Price, customers so far, team hours, budget |
| [motion-picker](buildingisart-playbook/skills/motion-picker/) | Chooses one main way to win customers for the next 90 days. | "How should we win our next customers?" | Your last ten customers and how they found you |
| [channel-test-sprint](buildingisart-playbook/skills/channel-test-sprint/) | Tests three marketing channels in four weeks against a pass mark set in advance. | "Plan a four-week test of three channels." | Customer, offer, budget and hours |
| [marketing-rhythm](buildingisart-playbook/skills/marketing-rhythm/) | One goal, named owners and one weekly meeting for a small marketing team. | "Organize our small marketing team." | The team, the revenue goal and who sells |
| [humanizer](buildingisart-playbook/skills/humanizer/) | Edits English or Hebrew text to sound like its writer, without changing the facts. | "Make this post sound like me." | The text, and something you wrote yourself |

### Run the numbers

| Skill | What it does | Say something like | Bring |
| --- | --- | --- | --- |
| [runway-map](buildingisart-playbook/skills/runway-map/) | A 13-week cash forecast in three versions, with the last week you can still act. | "How long does our cash last?" | Bank balance, expected income and costs with dates |
| [unit-economics](buildingisart-playbook/skills/unit-economics/) | Grow, fix or stop, for each customer type. | "Do we make money on each customer?" | Sales cost, customers won, price, cost to serve, churn |
| [pricing-reset](buildingisart-playbook/skills/pricing-reset/) | Sets a price from customer value and tests it on the next ten deals. | "Should we raise our price?" | Price, customer, and what they pay today without you |
| [monthly-numbers](buildingisart-playbook/skills/monthly-numbers/) | Turns the monthly accounts into one page and one decision. | "Put this month on one page." | This month, last month and the plan |

### Run the company

| Skill | What it does | Say something like | Bring |
| --- | --- | --- | --- |
| [founder-os](buildingisart-playbook/skills/founder-os/) | A two-hour weekly rhythm and a decision log for a small founding team. | "Set up a weekly routine for our team." | A description of your current week |
| [company-scorecard](buildingisart-playbook/skills/company-scorecard/) | Up to eight weekly numbers, each with an owner and a trigger. | "Which numbers should we track?" | The yearly goal, the team, what you track now |
| [founder-handover](buildingisart-playbook/skills/founder-handover/) | Moves work off the founder, one task and one guide at a time. | "I do everything myself. What do I hand over first?" | Last week's tasks with rough times |
| [hire-automate-outsource](buildingisart-playbook/skills/hire-automate-outsource/) | Finds the right fix for overloaded work before opening a new role. | "Should we hire for this?" | The tasks, hours a week and budget |

### Run the project

| Skill | What it does | Say something like | Bring |
| --- | --- | --- | --- |
| [friday-product-manager](friday-product-manager/) | Runs a [Friday](https://friday.buildingis.art) workspace: plans sprints, creates and moves tasks, triages the backlog, writes one-pagers and keeps notebook pages in order. | "What's on my plate in Friday?" | A connected Friday account |

`runway-map` and `unit-economics` come with an example file in their `assets` folder.

## Connect Friday

The skill works through Friday's MCP server, so you need a Friday account. In Claude Code:

```bash
claude mcp add --transport http friday https://mcp.buildingis.art
```

Then type `/mcp`, pick `friday`, choose **Authenticate** and approve. The steps for other apps are in Friday, under **Settings → Connectors**.

Try it: "What's on my plate in Friday?"

## Work with me

I'm Assaf Mashiah. I help founders and teams build products and move to an AI way of working. These skills are the methods I use. When you want a person in it with you, there are three ways to work together:

| Service | What it is |
| --- | --- |
| **Always-On Strategy Partner** | An embedded fractional CPO who challenges the roadmap and takes part in the decisions that matter. |
| **Fractional CTO and Product Lead** | One senior owner for product, technology, customers and your move to AI. |
| **Founding Builder** | A first builder who takes the product from idea to production and helps you win the first deals. |

**[See the services and book a call](https://www.buildingis.art/services)**

## Projects

Products I built and work I did for clients. [All projects, with the stories behind them](https://www.buildingis.art/projects).

| Project | What it is |
| --- | --- |
| [Friday](https://www.buildingis.art/lab/projects/friday) | Project management for teams that ship, where AI agents can work the board too. |
| [SottoAI](https://www.buildingis.art/lab/projects/sotto-ai) | Continuous attacks on voice and chat AI agents, so teams find what breaks first. Client work. |
| [Clinic Central](https://www.buildingis.art/lab/projects/clinic-central) | One workspace for a clinic, with AI that answers from the record. Client work, in progress. |
| [Auth](https://www.buildingis.art/lab/projects/auth) | Your own sign-in service, running in your Cloudflare account. |
| [Sharp Thought](https://www.buildingis.art/lab/projects/sharp-thought) | A private daily journal with guided paths. |
| [Calisthenics Care](https://www.buildingis.art/lab/projects/calisthenics-care) | Short bodyweight workouts at home, one challenge at a time. |
| [Herzliya Democratic Middle School](https://www.buildingis.art/lab/projects/herzliya-democratic-school) | The website and back office for a parent initiative to open a school. In progress. |

## Help

Something unclear or broken? [Open an issue](https://github.com/AssafMashiah/skills/issues) with the skill's name and what you asked it.

## License

[MIT](LICENSE)

## Credits

The founder skills come from the [playbook on buildingis.art](https://www.buildingis.art/projects).

These helped shape the other skills, and no text is copied from them:

- [Lean Canvas](https://leanspark.ai/learn/what-is-lean-canvas) by Ash Maurya, adapted from the Business Model Canvas by Strategyzer. The layout that `lean-canvas` describes for a printed page is licensed under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), not MIT.
- [Business Model Canvas](https://www.strategyzer.com/library/the-business-model-canvas) by Strategyzer, used by `startup-project-coach` along with the Lean Canvas
- [humanizer](https://github.com/blader/humanizer) by Siqi Chen
- [pm-skills](https://github.com/phuryn/pm-skills) by Paweł Huryn and [pm-skills](https://github.com/product-on-purpose/pm-skills) by product-on-purpose
- [pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) by Mohit Aggarwal
- [knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) by Anthropic
