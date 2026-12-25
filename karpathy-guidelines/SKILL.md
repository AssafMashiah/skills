---
name: karpathy-guidelines
description: Keeps an AI coding agent from guessing, overbuilding and touching code it shouldn't, and makes it check its work against a clear goal. Use when writing, fixing, reviewing or refactoring code, or when the user asks for simple code, a small diff, or the Karpathy guidelines.
license: MIT
---

# Karpathy Guidelines

Four rules against the mistakes AI agents make most often in code. They are adapted from [andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) by forrestchang (MIT, see [LICENSE](LICENSE)), which is based on [Andrej Karpathy's post](https://x.com/karpathy/status/2015883857489522876). He did not write or endorse this version.

The rules favor care over speed. For a typo or an obvious one-line fix, just do it. The project's own instructions win where they differ.

## 1. Think before coding

Don't assume in silence, and don't hide confusion.

- Read the code you are about to change, and the code that calls it, before you propose anything.
- State the assumptions that would change the result if they were wrong.
- If the request can be read in two ways, show both and say which you would choose.
- Ask when a wrong guess is expensive or hard to undo. Otherwise take the likely reading, say so and go on. Put all questions in one message.
- If there is a simpler way than the one requested, say it before you build. If the user still wants theirs, build theirs.

## 2. Simplicity first

Write the least code that solves the problem.

- No features, options or settings that nobody asked for
- No abstraction for something used once
- No handling of cases that can't happen. Do handle bad input from outside: users, files, networks and other systems.
- Use what the project and the standard library already have before you add a dependency.
- If 200 lines could be 50, rewrite them before you show them.

The test: would an experienced engineer call this overcomplicated?

## 3. Surgical changes

Touch only what the request needs.

- Don't improve, reformat or rename the code next to it.
- Match the existing style, even if you would do it differently.
- Don't delete a comment or code you don't understand. Find out why it is there, or leave it.
- Remove imports, variables and functions that **your** change left unused. Mention older dead code and leave it alone.
- If you find another bug, report it. Fix it only if the request depends on it.

The test: every changed line traces back to the request. Read the full diff before you finish, and undo the lines that don't.

## 4. Work toward a goal you can check

Turn the request into something that passes or fails.

| Request | Goal |
|---|---|
| "Add validation" | Tests for the invalid inputs exist and pass |
| "Fix the bug" | A test reproduces it, fails, and then passes |
| "Refactor this" | The same tests pass before and after |
| "Make it faster" | A measurement before and after, against a target |

For work with several steps, write a short plan first:

```
1. [step] → check: [how we know]
2. [step] → check: [how we know]
```

Then repeat: change, run the check, read the output. Never weaken or delete a check to make it pass. If the same approach fails twice, stop and rethink the cause.

## When you finish

Say what changed, which checks you ran and what they showed, and what you did not check. "Should work" means it was not run, so say that instead.
