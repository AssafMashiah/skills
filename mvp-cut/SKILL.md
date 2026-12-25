---
name: mvp-cut
description: Cuts a roadmap, feature list or backlog down to a six-week MVP by tying every item to a named hypothesis and removing what teaches nothing. Use when the user asks what to build first, how to scope or trim an MVP, how to prioritize features for a first version, or says the roadmap is too long.
---

# MVP Cut

Most twelve-week roadmaps are wish lists dressed as plans. The rule here is strict: every item serves a named hypothesis, or it goes. What stays is a six-week version whose job is to teach one thing.

## 1. Name the one thing

Ask, or draw from the material: **what must we learn in the next six weeks to decide whether to go on?** Write it as a hypothesis that can fail:

> We believe [these customers] will [do something visible] because [reason]. We'll know by [date] if [number].

"Users will like it" can't fail. "8 of 20 clinics send a second batch within a week" can. If there are several hypotheses, choose the one that ends the project if it is false. Get the user to confirm it before you cut, because everything below depends on it.

## 2. Sort every item

| Class | Test |
|---|---|
| **MUST LEARN** | Without it, the hypothesis can't be tested at all |
| **BY HAND** | The customer needs the result, but a person can produce it behind the scenes for the first twenty customers |
| **LATER** | It improves the story and doesn't change the test |
| **KILL** | It looks like work and moves no hypothesis |

Go through the whole list, including the items nobody questions: accounts, settings, dashboards, admin screens, notifications, a second platform. For each, give the class and a reason of one line.

Some things are never cut: what the law requires, protection of people's data, safety, and a way for the customer to reach a person. Make them small, and keep them.

If more than a third of the items are MUST LEARN, the cut wasn't deep enough. Go again.

## 3. Fit it into six weeks

- Order the work so that a real customer touches something by the end of week two.
- Use the team's own estimates. If there are none, mark yours as guesses.
- If it doesn't fit, cut scope. Don't add weeks or people.
- Keep week six for reading the result and deciding.

## 4. Give the result

```markdown
**We will learn:** [hypothesis, number, date]

| Item | Class | Why |
|---|---|---|

| Week | What ships | Who uses it | What we learn | Done when |
|---|---|---|---|---|

**Done by hand for now:** [task, who, hours a week]
**Not doing, and when to look again:** [item, trigger]
**After week six:** if [result], we [continue / change / stop]
```

"Done when" is a check that passes or fails, such as "a clinic books a visit without our help".

For the MUST LEARN items, offer user stories with acceptance criteria of the same kind. For each one, name the simplest version that would still teach the lesson. No settings, roles or options until a customer needs them.

## Rules

- Don't add features the user didn't list, unless the hypothesis can't be measured without them. Measuring it is usually the missing item.
- When the user defends an item, ask which hypothesis it serves. If there is a good answer, change the class.
- A cut item isn't a bad idea. Record it with the event that would bring it back.
