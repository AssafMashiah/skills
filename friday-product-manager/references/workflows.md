# Workflows

Each workflow below has: **When to use**, **Steps** (concrete), **Common mistakes**. Use them as the agent's playbook for the matching user request.

The five most common workflows are also summarised at the bottom of `SKILL.md`.

---

## Sprint planning

**When to use.** User says "plan next sprint", "let's kick off the next iteration", "fill the sprint for next week", or hands you a list of tasks they want in a sprint.

**Steps.**

1. **Find the project.** If the user names it ("FRIDAY"), call `friday_get_project({ projectKey: 'FRIDAY' })`. Otherwise `friday_list_projects({ workspaceId })` and pick the right one.
2. **See what's planned.** `friday_list_sprints({ projectKey, status: 'planned' })`. If there's an obvious slot (existing planned sprint that fits the timeframe), use it.
3. **Pull the backlog.** `friday_list_tasks({ projectKey, limit: 200 })`, then keep the tasks whose `sprintId` is null: `null` is not accepted as a filter. If it's > 200, narrow with `priority`, `assigneeUserId`, `columnId` or `dueAfter`; there is no paging.
4. **Score.** Group by priority. `urgent` first, then `high`, then `medium`. Within a priority, prefer earlier `dueDate`. If the user gave explicit picks, use those.
5. **Create or update a sprint.** If the user has a window ("next 2 weeks"), create one:
   - `friday_create_sprint({ projectKey, name, goal, startDate, endDate, idempotencyKey })`. `endDate > startDate`.
6. **Add tasks.** Batch up to 200 ids per call:
   - `friday_add_tasks_to_sprint({ sprintId, taskIds, idempotencyKey })`.
7. **Start the sprint** (only if the user asked): `friday_start_sprint({ sprintId, expectedVersion, idempotencyKey })`.

**Common mistakes.**

- Forgetting `idempotencyKey` — the call 400s.
- Passing `sprintId` on `friday_create_task` to put a new task directly in a sprint. Prefer creating first, then `friday_add_tasks_to_sprint` so the failure modes are independent.
- Calling `friday_start_sprint` on a sprint that's already started (returns `INVALID_STATUS`).
- Picking `endDate <= startDate` (`INVALID_DATES`).

---

## Backlog triage

**When to use.** User asks "triage the backlog", "what's stale?", "sort these by priority", or dumps a list of keys/links to clean up.

**Steps.**

1. **Pull candidates.** `friday_search({ workspaceId, query, limit: 100 })` or `friday_list_tasks({ projectKey, includeDone: false, limit: 200 })`.
2. **For each task you might touch:** `friday_get_task({ taskKey })` for the fresh `version` and to inspect labels/assignee/due.
3. **Decide per task:** keep as-is, update (priority / assignee / due), move to a column, archive, comment.
4. **Apply updates:**
   - `friday_update_task({ taskKey, expectedVersion, priority, dueDate, …, idempotencyKey })` for field edits. Pass the fields directly.
   - `friday_move_task({ taskKey, toColumnId, prevTaskKey?, nextTaskKey?, expectedVersion, idempotencyKey })` for column changes.
   - `friday_archive_task({ taskKey, expectedVersion, idempotencyKey })` for dead weight.
5. **On `VERSION_CONFLICT`:** re-fetch, retry once with new `version` + same `idempotencyKey`. If still conflicts, stop and surface.

**Common mistakes.**

- Batching updates with a single shared `expectedVersion`. You need per-task versions.
- Updating without an `idempotencyKey` — server 400s.
- Bulk-archiving without confirming with the user.

---

## Split work into a parent and subtasks

**When to use.** A user describes one shared outcome that has two or more separately testable pieces of work.

**Steps.**

1. **Search before creating.** `friday_search({ workspaceId, query, limit: 25 })` for likely titles and keywords. Read any candidate with `friday_get_task` before deciding it is a duplicate.
2. **Choose the shape.** Use one top-level parent only when the children deliver one shared outcome. Make one child per separately testable piece. If the outcomes can be delivered independently, create separate top-level tasks instead—do not invent a parent merely to group them.
3. **Create hierarchy at creation time.** Create the top-level parent with its acceptance criteria and a stable `idempotencyKey`. Create each child with either `friday_create_subtask({ parentTaskKey, ... })` or `friday_create_task({ parentTaskKey, ... })`; both create depth-2 children. Give every child its own acceptance criteria and stable idempotency key.
4. **Make dependencies explicit.** Use `friday_create_link({ sourceTaskKey, targetTaskKey, kind: 'blocks', idempotencyKey })` for ordering rather than hiding it in prose. Read every created task back with `friday_get_task` to confirm identity, parent, workspace, and version.
5. **Consolidate transparently.** If a prior task already covers the work, retain it and its history. Add a `duplicates` or `relates` link and a comment naming the canonical task. Archive only after the user confirms; never silently delete or replace an existing task.

**Generic example.** “Publish the release notes” has one shared outcome: create a parent task, then separately testable children for drafting the notes and verifying the published links. “Publish release notes” and “renew a certificate” have independent outcomes, so create two top-level tasks.

**Common mistakes.**

- Creating a child beneath another child. The maximum task depth is two; choose the top-level parent instead.
- Trying to use `friday_update_task` to move an existing task under a parent. It has no parent field and cannot reparent.
- Creating a replacement task then deleting the original. Preserve links, comments, and history through transparent consolidation.

---

## Daily standup

**When to use.** User says "what's on my plate today?", "give me a standup update", "what did I do yesterday?".

**Steps.**

1. **Today's work.** `friday_get_my_work({ workspaceId, includeDone: false, limit: 50 })`.
2. **Group by column.** The columns are: Backlog / To Do / In Progress / In Review / Done (for a fresh project). For each task, also include due date if it's today or overdue.
3. **Recently-completed** (if asked about yesterday): `friday_get_my_work({ includeDone: true, limit: 50 })` and filter on `completedAt` yourself.
4. **Identify blockers.** Tasks in `blocked` status, or in `in_progress` past their `dueDate`. For each one: surface to the user; offer to comment on the task.
5. **To ping someone**, the user mentions them in a comment in Friday, or posts one over HTTP with `mentions` (`references/http-api.md`). `friday_create_comment` has no mentions.

**Common mistakes.**

- Dumping raw JSON instead of summarising. Group by column and pick the top 3 per group.
- Writing `@name` in `friday_create_comment` and telling the user that the person was pinged.

---

## Write a one-pager

**When to use.** Default behaviour for any task created at `high` or `urgent`. Also when the user asks "draft a spec for FRIDAY-N", "write up the design", "flesh out the ticket".

**Steps.**

1. Read `assets/task-one-pager.md` for the template structure.
2. Gather context:
   - `friday_get_task({ taskKey })` — title, description, priority, labels.
   - `friday_get_page` for any pages already attached (`friday_search_pages({ workspaceId, query: title })` if needed).
3. **Find the docs root.** `friday_list_pages({ workspaceId, parentPageId: null })`. Pick a page that's likely the project's docs root — usually named like the project. If unsure, ask the user.
4. **Draft.** Fill in: Context, Goals, Non-goals, Requirements, Open questions, Sub-tasks. Each sub-task bullet becomes a `friday_create_subtask` after the page is up.
5. **Create the page.** `friday_create_page({ workspaceId, parentPageId, title, bodyMd, slug, idempotencyKey })`. Slug: lowercase-with-dashes, end with `-<taskKey>` for traceability (e.g. `login-redesign-friday-42`).
6. **Link it.** `friday_attach_task_to_page({ taskKey, pageId, note: 'One-pager' })`.
7. **Backlink on the task.** `friday_update_task({ taskKey, descriptionMd: existingDescription + '\n\nSee one-pager: ' + pageLink, expectedVersion, idempotencyKey })`. `descriptionMd` replaces the whole description, so send the existing text too.
8. **Spawn sub-tasks.** For each bullet in "Sub-tasks": `friday_create_subtask({ parentTaskKey, title, ... , idempotencyKey })`. Give each child its own stable `idempotencyKey` so a retry is safe.

**Common mistakes.**

- Creating a page as a member (contributor): only admins and owners can. Put the one-pager in the task instead.
- Forgetting `parentPageId` and creating an orphan at the root. Find the right docs parent first.
- Using a slug that's already taken. `SLUG_TAKEN` — try a suffix like `-v2`.
- Linking across workspaces (`CROSS_WORKSPACE`). Pick a page in the same workspace.

---

## Move work safely

**When to use.** Any column move, sprint reassignment, or status flip. Always go through this pattern.

**Steps.**

1. `friday_get_task({ taskKey })` — capture `version`, `columnId`, `position`.
2. Decide the target. For a column move, list columns via `friday_list_columns({ projectKey })`. For a re-order within a column, list siblings via `friday_list_tasks({ projectKey, columnId })`.
3. Build the move:
   - `toColumnId` — the destination column id.
   - `prevTaskKey` / `nextTaskKey` — neighbours in the destination column to compute the position via midpoint. Leave out both → end of column.
4. `friday_move_task({ taskKey, toColumnId, prevTaskKey?, nextTaskKey?, expectedVersion, idempotencyKey })`.
5. If `VERSION_CONFLICT` → `friday_get_task` again, retry once with new `version` + same `idempotencyKey`. Two conflicts in a row → ask the user to wait.

**Common mistakes.**

- Sending raw `position` instead of `prev` / `next`. The server computes position from the midpoint; clients don't set it.
- Mixing `prevTaskKey` / `nextTaskKey` from different columns. They must live in the destination column.

---

## Workspace setup (cold start)

**When to use.** The user just joined a new workspace and wants to bootstrap it.

**Steps.**

1. `friday_whoami` — confirm the token.
2. `friday_list_workspaces` — find the workspace id by name.
3. `friday_list_projects({ workspaceId })` — see what's there.
4. If empty, create a project (admins and owners only):
   - `friday_create_project({ workspaceId, key: 'PROJ', name: 'My Project', color: '#5b6cff', idempotencyKey })`.
5. `friday_list_columns({ projectKey: 'PROJ' })` to confirm the default columns (Backlog / To Do / In Progress / In Review / Done).
6. Spawn a few starter tasks: `friday_create_task({ projectKey: 'PROJ', title: '...', priority: 'high', idempotencyKey })`.
7. If the user wants sprints: `friday_create_sprint({ projectKey, name, goal, startDate, endDate, idempotencyKey })`.

**Common mistakes.**

- Project keys must be 2-6 uppercase chars, starting with a letter (`INVALID_PROJECT_KEY`).
- `KEY_TAKEN` if the project key is already used in the workspace.
- A board key is unique inside its **workspace**, not across the database — two
  workspaces may each own a "GYM" board. A task key is `KEY-N` and is unique
  inside its **board**, so both workspaces can have a `GYM-1`. When a key names
  more than one board you can reach, the tool answers `AMBIGUOUS_PROJECT_KEY`
  and lists the candidates: repeat the call with `workspaceId` to say which
  workspace you mean, instead of picking one.

---

## Search and rescue

**When to use.** User says "find that task about X", "where did I put Y?", "is there already a ticket for this?".

**Steps.**

1. `friday_search({ workspaceId, query, limit: 25 })`. Run before creating anything — duplicate detection.
2. If it's a page: `friday_search_pages({ workspaceId, query, limit: 25 })`.
3. For "find by key" (e.g. user typed `FRIDAY-42`): `friday_get_task({ taskKey: 'FRIDAY-42' })`.

**Common mistakes.**

- Confusing `friday_search` (tasks) with `friday_search_pages` (notebook).
- Case-insensitive but not fuzzy. The query is `LIKE %query%`, so partial substrings work; full-text relevance doesn't.
