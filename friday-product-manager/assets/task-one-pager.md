# Task one-pager template

Fill in each section. Keep it tight — under ~600 words. The agent reads this template before calling `friday_create_page`, so headings and order are stable. The agent can rename, add, or remove sub-sections if the task warrants it (e.g. add "Compliance" for regulated work), but the default structure below is what to reach for.

---

# <Title — restate the task in a sentence>

**Status:** Draft
**Owner:** <assignee display name or "@userId">
**Priority:** <low | medium | high | urgent>
**Target:** <milestone name or due date or "next sprint">
**Refs:** <link to any existing tickets, docs, or research — or "none">

## Context

Two short paragraphs. What is the situation? Why are we doing this now? Reference the originating customer signal, incident, or strategic theme.

## Goals

- Bullet list. Each goal is one observable outcome.

## Non-goals

- Bullet list. What we are explicitly *not* doing in this slice. This prevents scope creep.

## Requirements

Numbered list. Each requirement is testable.

1. …
2. …

## Open questions

- Bullet list. Each question has an owner (`@userId` or "TBD"). The agent should surface these in a standup so they don't rot.

## Sub-tasks

- [ ] … (becomes `friday_create_subtask` after the page is up)
- [ ] …
- [ ] …

## Definition of done

- [ ] … (the conditions that flip the task to `done`; each one passes or fails, and says how to check it)

---

## Notes for the agent

- **Markdown only.** The page body is canonical Markdown. TipTap round-trips it on the client.
- **Slug.** `lowercase-with-dashes`, end with the task key for traceability (e.g. `login-redesign-friday-42`).
- **Hierarchy.** If the project already has a docs root, set `parentPageId` to it. Don't create root pages unless the user asked.
- **Link the page back to the task.** Use `friday_attach_task_to_page`. After the page exists, add a line with its link to the end of the task's existing description. `descriptionMd` replaces the whole text, so send the old text too.
- **Spawn sub-tasks after the page is up.** The bullets become `friday_create_subtask` calls with `parentTaskKey` set to the original task. Cap at depth 2 — these are leaf-level children.
- **Idempotency.** Reuse the same `idempotencyKey` per logical op so retries are safe.
- **Encourage re-use.** If the user has an existing page that's close, propose editing it instead of creating a new one.
