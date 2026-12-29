# Skills for Reichman University students

Free skills that help your team take a venture project from a first need to the final presentation, with an AI agent such as Claude. Start with the coach, and add the others when you need them.

[Install](#install) · [Start with the coach](#start-with-the-coach) · [The rest of the skills](#the-rest-of-the-skills) · [Work well with it](#work-well-with-it)

## Install

### Claude app

1. [Download the skills](https://github.com/AssafMashiah/skills/archive/refs/heads/main.zip) and unzip the file.
2. Open `buildingisart-playbook/skills` and zip the `startup-project-coach` folder.
3. Upload the zip in Claude. [Claude's help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude) shows where.

Repeat steps 2 and 3 for any other skill you want.

### Claude Code

This installs the coach and the other founder skills together:

```bash
claude plugin marketplace add AssafMashiah/skills
claude plugin install buildingisart-playbook@buildingisart
```

## Start with the coach

[startup-project-coach](../buildingisart-playbook/skills/startup-project-coach/) asks questions, challenges weak evidence and keeps your project in one record. Paste this to begin:

```text
We have a startup project. Where do we begin?
```

It takes you through eight stages:

| Stage | What you finish with |
| --- | --- |
| 1. Surface the need | One sentence about a specific person and what they are trying to get done |
| 2. Interview | Notes from real conversations, about one a week or more |
| 3. Validate | A clear answer: validated, not yet, or not supported |
| 4. How Might We | One question to design for |
| 5. Lean Canvas | One page that separates evidence from assumptions |
| 6. Three solutions | Three different options for each key feature, and a reasoned choice |
| 7. Business Model Canvas | How the business around your solution works |
| 8. Presentation | A story that runs from the need to the solution |

Stages 4 to 8 open once your interviews support the need. The default bar is five real interviews, with three people describing the same problem from their own experience. If your instructor sets a different bar, tell the coach and it will use that one.

### Come back to it

- **In the Claude app:** save the project record the coach gives you at the end, and paste it in when you return.
- **In Claude Code:** open the same project folder. The coach keeps the record in `project-record.md`.

Useful things to say along the way:

- "Here are our interview notes. Did we validate the need?"
- "Help us prepare questions for our next interview."
- "Our deadline is next week. What should we do first?"

## The rest of the skills

Each one does a single job. Use it when that job comes up in your project.

### Discover and validate

| Skill | What it does | Say something like |
| --- | --- | --- |
| [discovery-sprint](../buildingisart-playbook/skills/discovery-sprint/) | Ten customer interviews in two weeks, ending in a one-page "What we heard" memo. | "Prepare ten customer interviews for my idea." |
| [competitor-finder](../buildingisart-playbook/skills/competitor-finder/) | Finds real competitors with live research, dated sources and a check that each one is still active. | "Who are my competitors? Here is my site." |
| [lean-canvas](../buildingisart-playbook/skills/lean-canvas/) | Fills in a Lean Canvas, marks what is proven and what is a guess, and tests the riskiest guess. | "Make a lean canvas for this idea." |
| [red-team](../buildingisart-playbook/skills/red-team/) | Attacks an idea or pitch like a skeptical investor and shows which claims hold it up. | "Red team this pitch." |

### Build and go to market

| Skill | What it does | Say something like |
| --- | --- | --- |
| [mvp-cut](../buildingisart-playbook/skills/mvp-cut/) | Cuts a roadmap down to a six-week MVP that teaches one thing. | "Cut this roadmap to a six-week MVP." |
| [motion-picker](../buildingisart-playbook/skills/motion-picker/) | Chooses one main way to win customers for the next 90 days. | "How should we win our next customers?" |
| [gtm-planner](../buildingisart-playbook/skills/gtm-planner/) | A 90-day go-to-market plan with one segment, one motion, and a check that the team has the hours. | "Build a 90-day go-to-market plan." |
| [channel-test-sprint](../buildingisart-playbook/skills/channel-test-sprint/) | Tests three marketing channels in four weeks against a pass mark set in advance. | "Plan a four-week test of three channels." |
| [marketing-rhythm](../buildingisart-playbook/skills/marketing-rhythm/) | One goal, named owners and one weekly meeting for a small marketing team. | "Organize our small marketing team." |
| [humanizer](../buildingisart-playbook/skills/humanizer/) | Edits English or Hebrew text to sound like its writer, without changing the facts. | "Make this post sound like me." |
| [friday-product-manager](../friday-product-manager/) | Runs a [Friday](https://friday.buildingis.art) workspace: plans sprints, creates and moves tasks, triages the backlog, writes one-pagers and keeps notebook pages in order. | "What's on my plate in Friday?" |

`friday-product-manager` needs a [Friday](https://friday.buildingis.art) account and [its own setup](../README.md#connect-friday).

### Economics and fundraising

| Skill | What it does | Say something like |
| --- | --- | --- |
| [pricing-reset](../buildingisart-playbook/skills/pricing-reset/) | Sets a price from customer value and tests it on the next ten deals. | "Should we raise our price?" |
| [unit-economics](../buildingisart-playbook/skills/unit-economics/) | Grow, fix or stop, for each customer type. | "Do we make money on each customer?" |
| [runway-map](../buildingisart-playbook/skills/runway-map/) | A 13-week cash forecast in three versions, with the last week you can still act. | "How long does our cash last?" |
| [monthly-numbers](../buildingisart-playbook/skills/monthly-numbers/) | Turns the monthly accounts into one page and one decision. | "Put this month on one page." |
| [investor-teardown](../buildingisart-playbook/skills/investor-teardown/) | Rebuilds a pitch deck around one sentence, and finds the weakest and the missing slide. | "Take my deck apart." |

### Run the team

| Skill | What it does | Say something like |
| --- | --- | --- |
| [founder-os](../buildingisart-playbook/skills/founder-os/) | A two-hour weekly rhythm and a decision log for a small founding team. | "Set up a weekly routine for our team." |
| [company-scorecard](../buildingisart-playbook/skills/company-scorecard/) | Up to eight weekly numbers, each with an owner and a trigger. | "Which numbers should we track?" |
| [founder-handover](../buildingisart-playbook/skills/founder-handover/) | Moves work off the founder, one task and one guide at a time. | "I do everything myself. What do I hand over first?" |
| [hire-automate-outsource](../buildingisart-playbook/skills/hire-automate-outsource/) | Finds the right fix for overloaded work before opening a new role. | "Should we hire for this?" |

## Work well with it

- **Do the interviews yourselves.** The coach can help you practise, but only real people count as evidence.
- **Protect the people you interview.** Ask permission to take notes. Use initials or a role, and leave out contact details.
- **Check the facts.** AI makes mistakes. Open the sources before a number goes on a slide.
- **Follow your course's rules on AI.** If you are unsure what is allowed or what to disclose, ask your instructor.
- **Make it yours.** You will present this and answer questions about it, so rewrite anything you couldn't defend.

## Help

If a skill is unclear or gets something wrong, [open an issue](https://github.com/AssafMashiah/skills/issues) with its name and what you asked. Issues are public, so leave out names, interview notes and your project idea.

## About

I'm Assaf Mashiah. I made these skills for founders and teams, and they are free to use under the [MIT license](../LICENSE). See my [mentorship for Reichman GMBA founders](https://www.buildingis.art/mentorship), my [services](https://www.buildingis.art/services) and my [projects](https://www.buildingis.art/projects).

This page is my own work and is not an official university page.
