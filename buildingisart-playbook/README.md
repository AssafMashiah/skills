# Building is Art Playbook

20 skills for founders, from the first customer interview to the weekly numbers. They come from the [playbook on buildingis.art](https://www.buildingis.art/projects) by Assaf Mashiah.

## Install in Claude Code

```bash
claude plugin marketplace add AssafMashiah/skills
claude plugin install buildingisart-playbook@buildingisart
```

## Find the customer and the market

| Skill | What it does |
| --- | --- |
| [startup-project-coach](skills/startup-project-coach/) | Coaches a student or founder team from a first need to the final presentation, and asks for real interviews before solutions. |
| [discovery-sprint](skills/discovery-sprint/) | Ten customer interviews in two weeks, ending in a one-page "What we heard" memo. |
| [competitor-finder](skills/competitor-finder/) | Finds real competitors with live research, dated sources and a check that each one is still active. |
| [lean-canvas](skills/lean-canvas/) | Fills in a Lean Canvas, marks what is proven and what is a guess, and tests the riskiest guess. |
| [red-team](skills/red-team/) | Attacks an idea or pitch like a skeptical investor and shows which claims hold it up. |
| [mvp-cut](skills/mvp-cut/) | Cuts a roadmap down to a six-week MVP that teaches one thing. |
| [investor-teardown](skills/investor-teardown/) | Rebuilds a pitch deck around one sentence, and finds the weakest and the missing slide. |

## Win customers

| Skill | What it does |
| --- | --- |
| [gtm-planner](skills/gtm-planner/) | A 90-day go-to-market plan with one segment, one motion, and a check that the team has the hours. |
| [motion-picker](skills/motion-picker/) | Chooses one main way to win customers for the next 90 days. |
| [channel-test-sprint](skills/channel-test-sprint/) | Tests three marketing channels in four weeks against a pass mark set in advance. |
| [marketing-rhythm](skills/marketing-rhythm/) | One goal, named owners and one weekly meeting for a small marketing team. |
| [humanizer](skills/humanizer/) | Edits English or Hebrew text to sound like its writer, without changing the facts. |

## Run the numbers

| Skill | What it does |
| --- | --- |
| [runway-map](skills/runway-map/) | A 13-week cash forecast in three versions, with the last week you can still act. |
| [unit-economics](skills/unit-economics/) | Grow, fix or stop, for each customer type. |
| [pricing-reset](skills/pricing-reset/) | Sets a price from customer value and tests it on the next ten deals. |
| [monthly-numbers](skills/monthly-numbers/) | Turns the monthly accounts into one page and one decision. |

## Run the company

| Skill | What it does |
| --- | --- |
| [founder-os](skills/founder-os/) | A two-hour weekly rhythm and a decision log for a small founding team. |
| [company-scorecard](skills/company-scorecard/) | Up to eight weekly numbers, each with an owner and a trigger. |
| [founder-handover](skills/founder-handover/) | Moves work off the founder, one task and one guide at a time. |
| [hire-automate-outsource](skills/hire-automate-outsource/) | Finds the right fix for overloaded work before opening a new role. |

## Use them

Ask in your own words, and the agent picks the skill. If you don't have everything in the last column, start anyway: the skill asks for what is missing, or works with a guess and marks it.

| Skill | Say something like | Bring |
| --- | --- | --- |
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

## What it runs and sends

The plugin contains instructions and example data, with no scripts, hooks, MCP connectors or server.

`startup-project-coach` reads and creates or updates `project-record.md` and interview notes in the project folder when file access is available. In chat-only use, it returns the record for the user to save. It asks for initials or roles rather than interviewees' full names or contact details.

Skills including `competitor-finder` and `red-team` may ask the host agent to search the web and open public pages using its available tools. Queries can include company or market context supplied by the user and are sent through the host's search service. The plugin does not specify a search provider.

[Privacy](https://github.com/AssafMashiah/skills/blob/main/buildingisart-playbook/README.md#privacy)

## Privacy

This policy covers the Building is Art Playbook plugin itself. The hosting assistant and any search or website providers have their own policies and settings.

The plugin is instructions and example data; it has no server or MCP connector. Users may provide venture details and interview notes to the host. The local record and web-search behavior are described in "What it runs and sends" above. Search queries may be sent to the host's search service and public pages may be fetched.

Project records and interview notes written by the host remain in the user's working folder until the user changes or deletes them. The plugin does not set a retention period for the host or search providers; use their controls and policies for data they hold.

Questions about the plugin can be raised through [GitHub issues](https://github.com/AssafMashiah/skills/issues).

## Help

Report a problem in [GitHub issues](https://github.com/AssafMashiah/skills/issues).

## Work with me

Want a person in it with you? See my [services](https://www.buildingis.art/services) and [projects](https://www.buildingis.art/projects).

## License and credits

[MIT](LICENSE). These helped shape some of the skills, and no text is copied from them:

- [Lean Canvas](https://leanspark.ai/learn/what-is-lean-canvas) by Ash Maurya, adapted from the Business Model Canvas by Strategyzer. The layout that `lean-canvas` describes for a printed page is licensed under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), not MIT.
- [Business Model Canvas](https://www.strategyzer.com/library/the-business-model-canvas) by Strategyzer, used by `startup-project-coach` along with the Lean Canvas
- [humanizer](https://github.com/blader/humanizer) by Siqi Chen
- [pm-skills](https://github.com/phuryn/pm-skills) by Paweł Huryn and [pm-skills](https://github.com/product-on-purpose/pm-skills) by product-on-purpose
- [pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) by Mohit Aggarwal
- [knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) by Anthropic
