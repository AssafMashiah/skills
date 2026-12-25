# Tool reference

Full parameter list for every `friday_*` MCP tool. Grouped by domain. The shape `Params` is the Zod input schema; `Returns` is the success response body; `Errors` are the codes you should expect.

For tools that take `idempotencyKey`, generate a stable key per logical operation (e.g. `sha256(op:entity:newState:v).slice(0,16)`) and reuse it on retry. For tools that take `expectedVersion`, call `friday_get_*` first to capture the current `version`.

For tools whose parameters are **id-or-key** for a task or page, both forms are accepted; the key form is preferred because it survives across pages.

---

## Identity

### friday_whoami

Return the calling user, token, and granted scopes.

| Params | none |
|---|---|
| Returns | `{ userId, tokenId, tokenName, scopes: ApiTokenScope[], ratePerMinute, agent, agents }` |
| Errors | `UNAUTH` |

---

## Projects

### friday_list_projects

| Params | `workspaceId: string` |
|---|---|
| Returns | `Project[]` (excludes archived) |
| Errors | `FORBIDDEN` (missing `project:read`) |

### friday_get_project

| Params | `projectKey: string, workspaceId?: string` (e.g. `FRIDAY`) |
|---|---|
| Returns | `Project` |
| Errors | `NOT_FOUND` |

### friday_list_columns

| Params | `projectKey: string, workspaceId?: string` |
|---|---|
| Returns | the board's columns in order, with their ids, names and status kinds |
| Errors | `NOT_FOUND`, `FORBIDDEN` (missing `project:read`) |

### friday_create_workspace

| Params | `name: string (1-80), slug?: string (lowercase-with-dashes), idempotencyKey: string` |
|---|---|
| Returns | `{ id, slug, name, role: 'owner' }` |
| Errors | `SLUG_TAKEN`, `FORBIDDEN`, `INSUFFICIENT_SCOPE` (needs `workspace:write` on an all-workspaces, non-viewer token) |

### friday_create_project

| Params | `workspaceId: string, key: string (2-6 upper), name: string, color?: #hex, icon?: string, description?: string, idempotencyKey: string` |
|---|---|
| Returns | `Project` |
| Errors | `KEY_TAKEN`, `FORBIDDEN`, `INVALID_PROJECT_KEY` |

### friday_update_project

| Params | `projectId: string, name?: string, description?: string, color?: #hex, icon?: string, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `Project` |
| Errors | `VERSION_CONFLICT`, `FORBIDDEN`, `NOT_FOUND` |

### friday_archive_project

| Params | `projectId: string, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `{ id, archived: true }` |
| Errors | `VERSION_CONFLICT`, `FORBIDDEN`, `NOT_FOUND` |

---

## Workspace transfers

Move a board, or a page with all its sub-pages, to another workspace.
Needs `workspace:write` plus a non-viewer scope on both
workspaces. A board needs its project lead or a source owner or admin. A page
needs a source owner or admin. So does the destination.

### friday_preview_transfer

- Params: `kind: 'project' | 'page'`, `projectKey?: string` (for a board),
  `workspaceId?: string` (narrows the board key to one workspace),
  `pageId?: string` (for a page), `targetWorkspaceId: string`,
  `targetParentPageId?: string | null` (pages; null is the notebook root).
- Returns: `{ kind, id, label, sourceWorkspaceId, targetWorkspaceId,
  targetWorkspaceName, targetParentPageId, counts, usersLosingAccess,
  removals, detach, slugRenames, keyRenames, depth, size, expectedVersion }`.
  Writes nothing.
- Errors: `NOT_FOUND`, `INSUFFICIENT_ROLE`, `INSUFFICIENT_SCOPE`,
  `SAME_WORKSPACE`, `DESTINATION_NOT_FOUND`, `DESTINATION_NOT_ELIGIBLE`,
  `DESTINATION_ARCHIVED`, `UNIT_ARCHIVED`, `PARENT_NOT_FOUND`,
  `PARENT_ARCHIVED`, `DEPTH_EXCEEDED`, `TOO_LARGE`.

### friday_execute_transfer

- Params: the preview params plus `expectedVersion: string` (from the
  preview) and `idempotencyKey: string`.
- Returns: `{ status: 'moved' | 'already_moved', kind, id, sourceWorkspaceId,
  targetWorkspaceId, path, summary }`.
- Errors: the preview errors, plus `STALE_PLAN` when anything changed since
  the preview (preview again and show the user the new summary).
- Effects: users without destination membership lose access (assignee
  cleared; board membership, watchers and personal layouts removed; pending
  board invites revoked). References that cross workspaces are detached. Ids
  are kept, and so are the board and task keys — unless the destination
  already owns that board key, in which case the board is re-keyed
  (`keyRenames` in the preview, e.g. `GYM` → `GYM2`) and its task keys follow
  it (`GYM-1` → `GYM2-1`).

---

## Tasks

### friday_list_tasks

| Params | `projectKey: string, workspaceId?: string, sprintId?: string, columnId?: string, assigneeUserId?: string, priority?: 'low'|'medium'|'high'|'urgent', dueBefore?: ISO, dueAfter?: ISO, includeDone?: bool (default false), limit?: 1..200 (default 50)` |
|---|---|
| Returns | `Task[]` (sorted by `position`) |
| Errors | `FORBIDDEN` (missing `task:read`), `NOT_FOUND` |

### friday_get_task

| Params | `taskKey: string, workspaceId?: string` (e.g. `FRIDAY-123`) |
|---|---|
| Returns | `Task` |
| Errors | `NOT_FOUND`, `FORBIDDEN` |

### friday_search

| Params | `workspaceId?: string, projectKey?: string, query: string (1..200), limit?: 1..100 (default 25)` |
|---|---|
| Returns | `Task[]` (sorted by `updatedAt desc`) |
| Errors | `FORBIDDEN` |

### friday_get_my_work

| Params | `workspaceId?: string, includeDone?: bool (default false), limit?: 1..200 (default 50)` |
|---|---|
| Returns | `Task[]` (sorted by `dueDate asc`, nulls last) |
| Errors | `FORBIDDEN` |

### friday_create_task

| Params | `projectKey: string, workspaceId?: string, title: string (1..500), descriptionMd?: string, columnId?: string, columnName?: string, priority?: 'low'|'medium'|'high'|'urgent' (default 'medium'), assigneeUserId?: string, storyPoints?: 0..99, dueDate?: ISO, parentTaskKey?: string, sprintId?: string, labelNames?: string[], idempotencyKey: string` |
|---|---|
| Returns | `{ id, key, task: Task }` (e.g. `{ id, key: "FRIDAY-124", task: {...} }`) |
| Errors | `NOT_FOUND` (project/column/parent), `NO_COLUMN`, `FORBIDDEN`, `LABEL_NOT_ON_BOARD` |

`labelNames` puts labels on the new task. A name with no label creates a workspace label on every board.

The key is auto-allocated as `KEY-<next>`. If both `columnId` and `columnName` are omitted, the task lands in the first non-archived column. When `parentTaskKey` is set, this creates a depth-2 child; make the parent a top-level task.

### friday_create_subtask

| Params | `parentTaskKey: string, workspaceId?: string, title: string, descriptionMd?: string, assigneeUserId?: string, priority?: enum, storyPoints?: number, dueDate?: ISO, idempotencyKey: string` |
|---|---|
| Returns | `{ id, key, task: Task }` |
| Errors | `NOT_FOUND`, `FORBIDDEN`, `DEPTH_EXCEEDED` (cap is 2) |

This is equivalent to `friday_create_task({ parentTaskKey, ... })` for hierarchy: both create depth-2 children. `DEPTH_EXCEEDED` means the proposed parent is already a child; choose a top-level parent instead.

### friday_update_task

| Params | `taskKey: string, workspaceId?: string, expectedVersion: number, status?: 'open'|'in_progress'|'in_review'|'done'|'blocked'|'cancelled', title?: string, descriptionMd?: string, coverImage?: string|null, priority?: enum, assigneeUserId?: string|null, storyPoints?: number|null, dueDate?: ISO|null, sprintId?: string|null, labelNames?: string[], agentIds?: string[] (max 20), instruction?: string, idempotencyKey: string` |
|---|---|
| Returns | `Task` (with `labels`) |
| Errors | `VERSION_CONFLICT`, `NOT_FOUND`, `FORBIDDEN`, `LABEL_NOT_ON_BOARD` |

`descriptionMd` replaces the whole description. `labelNames` replaces the task's labels; `[]` removes them all. `agentIds` tags agents (`friday_list_agents`) and hands them the work, with `instruction` saying what to do.

`coverImage` is the image on the card: the address of an image already uploaded to this task (see `http-api.md`).

Pass `null` to clear `coverImage`, `assigneeUserId`, `storyPoints`, `dueDate`, `sprintId`. There is no parent field: `friday_update_task` cannot reparent an existing task.

### friday_move_task

| Params | `taskKey: string, workspaceId?: string, toColumnId: string, prevTaskKey?: string, nextTaskKey?: string, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `Task` |
| Errors | `VERSION_CONFLICT`, `NOT_FOUND`, `FORBIDDEN`, `COLUMN_NOT_EMPTY` |

Position is computed from `prev` and `next` (midpoint). Leave out both to push to the end of the column.

### friday_archive_task

| Params | `taskKey: string, workspaceId?: string, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `{ id, archived: true }` |
| Errors | `VERSION_CONFLICT`, `NOT_FOUND`, `FORBIDDEN` |

### friday_restore_task

| Params | `taskKey: string, workspaceId?: string, idempotencyKey: string` |
|---|---|
| Returns | `Task` |
| Errors | `NOT_FOUND`, `FORBIDDEN` |

### friday_delete_task

| Params | `taskKey: string, workspaceId?: string, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `{ id, deleted: true }` |
| Errors | `VERSION_CONFLICT`, `NOT_FOUND`, `FORBIDDEN` |

**Hard-delete. Confirm with the user before calling.**

### friday_attach_to_milestone

| Params | `taskKey: string, workspaceId?: string, milestoneId: string|null, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `Task` |
| Errors | `VERSION_CONFLICT`, `NOT_FOUND`, `FORBIDDEN`, `CROSS_WORKSPACE` |

Pass `null` to detach from any milestone.

---

## Sprints

### friday_list_sprints

| Params | `projectKey: string, workspaceId?: string, status?: 'planned'|'active'|'completed'|'cancelled'` |
|---|---|
| Returns | `Sprint[]` |
| Errors | `FORBIDDEN`, `NOT_FOUND` |

### friday_get_active_sprint

| Params | `projectKey: string, workspaceId?: string` |
|---|---|
| Returns | `Sprint | null` |
| Errors | `NOT_FOUND` |

### friday_create_sprint

| Params | `projectKey: string, workspaceId?: string, name: string, goal?: string, startDate: ISO, endDate: ISO, idempotencyKey: string` |
|---|---|
| Returns | `Sprint` |
| Errors | `INVALID_DATES` (`endDate > startDate`), `FORBIDDEN`, `NOT_FOUND` |

### friday_update_sprint

| Params | `sprintId: string, name?: string, goal?: string, startDate?: ISO, endDate?: ISO, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `Sprint` |
| Errors | `VERSION_CONFLICT`, `INVALID_DATES`, `NOT_FOUND`, `FORBIDDEN` |

### friday_start_sprint

| Params | `sprintId: string, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `Sprint` |
| Errors | `VERSION_CONFLICT`, `INVALID_STATUS` (already started/completed/cancelled), `NOT_FOUND` |

### friday_complete_sprint

| Params | `sprintId: string, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `Sprint` (with `metrics: { total, completed, carryover, completedAt }`) |
| Errors | `VERSION_CONFLICT`, `INVALID_STATUS`, `NOT_FOUND` |

### friday_add_tasks_to_sprint

| Params | `sprintId: string, taskIds: string[] (task ids or task keys, max 200), idempotencyKey: string` |
|---|---|
| Returns | `{ sprintId, added: number }` |
| Errors | `FORBIDDEN`, `NOT_FOUND` |

### friday_remove_tasks_from_sprint

| Params | `sprintId: string, taskIds: string[] (task ids or task keys, max 200), idempotencyKey: string` |
|---|---|
| Returns | `{ sprintId, removed: number }` |
| Errors | `FORBIDDEN`, `NOT_FOUND` |

---

## Milestones

### friday_list_milestones

| Params | `projectKey: string, workspaceId?: string, includeArchived?: bool` |
|---|---|
| Returns | `Milestone[]` |
| Errors | `FORBIDDEN`, `NOT_FOUND` |

### friday_create_milestone

| Params | `projectKey: string, workspaceId?: string, name: string, description?: string, dueDate?: ISO, status?: 'planned'|'in_progress'|'completed'|'missed' (default 'planned'), color?: #hex, idempotencyKey: string` |
|---|---|
| Returns | `Milestone` |
| Errors | `FORBIDDEN`, `NOT_FOUND` |

### friday_update_milestone

| Params | `milestoneId: string, name?: string, description?: string, dueDate?: ISO|null, status?: enum, color?: #hex|null, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `Milestone` |
| Errors | `VERSION_CONFLICT`, `FORBIDDEN`, `NOT_FOUND` |

### friday_archive_milestone

| Params | `milestoneId: string, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `{ id, archived: true }` |
| Errors | `VERSION_CONFLICT`, `FORBIDDEN`, `NOT_FOUND` |

Detaches the milestone from every task that referenced it.

---

## Labels

Labels belong to the workspace. A label is available on every board unless
`projectIds` limits it to some boards. Names are unique per workspace.

### friday_list_labels

| Params | `projectKey?: string, workspaceId?: string` (one of them) |
|---|---|
| Returns | `Label[]` — with `projectKey`, the labels offered on that board; with `workspaceId`, every active label |
| Errors | `FORBIDDEN`, `NOT_FOUND` |

### friday_create_label

| Params | `workspaceId?: string, projectKey?: string, name: string (1..40), color: #hex, projectKeys?: string[], idempotencyKey: string` |
|---|---|
| Returns | `Label` |
| Errors | `LABEL_EXISTS`, `FORBIDDEN`, `NOT_FOUND` |

`projectKey` only picks the workspace. `projectKeys` limits the label to those
boards; omit it for every board.

### friday_update_label

| Params | `labelId: string, name?: string, color?: #hex, projectKeys?: string[], expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `Label` |
| Errors | `VERSION_CONFLICT`, `LABEL_EXISTS`, `FORBIDDEN`, `NOT_FOUND` |

`projectKeys: []` makes the label available on every board again. Narrowing a
label keeps it on the tasks that already carry it.

### friday_delete_label

| Params | `labelId: string, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `{ id, deleted: true }` |
| Errors | `VERSION_CONFLICT`, `FORBIDDEN`, `NOT_FOUND` |

**Confirm first.**

### friday_attach_label

| Params | `taskKey: string, workspaceId?: string, labelId?: string, labelName?: string, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `Task` (with refreshed labels) |
| Errors | `VERSION_CONFLICT`, `NOT_FOUND`, `FORBIDDEN`, `LABEL_NOT_ON_BOARD` |

### friday_detach_label

| Params | `taskKey: string, workspaceId?: string, labelId?: string, labelName?: string, idempotencyKey: string` |
|---|---|
| Returns | `Task` (with refreshed labels) |
| Errors | `NOT_FOUND`, `FORBIDDEN` |

---

## Links (task ↔ task)

### friday_create_link

| Params | `sourceTaskKey: string, workspaceId?: string, targetTaskKey: string, kind: 'blocks'|'relates'|'duplicates' (default 'blocks'), idempotencyKey: string` |
|---|---|
| Returns | `{ id, sourceTaskKey, targetTaskKey, kind }` |
| Errors | `CYCLE` (only on `blocks`), `LINK_EXISTS`, `SELF_LINK`, `NOT_FOUND` (both tasks must be on the same board), `FORBIDDEN` |

### friday_delete_link

| Params | `linkId: string, idempotencyKey: string` |
|---|---|
| Returns | `{ id, deleted: true }` |
| Errors | `NOT_FOUND`, `FORBIDDEN` |

---

## Comments

### friday_list_comments

| Params | `taskKey: string, workspaceId?: string` |
|---|---|
| Returns | `Comment[]` (sorted by `createdAt asc`) |
| Errors | `NOT_FOUND`, `FORBIDDEN` |

### friday_create_comment

| Params | `taskKey: string, workspaceId?: string, body: string (1..10000)` |
|---|---|
| Returns | `{ id, taskKey, body, taskId, authorUserId, bodyMd, version, createdAt, updatedAt }`; use `version` as `expectedVersion` to edit or delete |
| Errors | `NOT_FOUND`, `FORBIDDEN` |

`mentions` creates notifications and watch rows automatically. Markdown body.

### friday_update_comment

| Params | `commentId: string, body: string, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `Comment` |
| Errors | `VERSION_CONFLICT`, `FORBIDDEN` |

You can only edit your own comments unless you have admin scope.

### friday_delete_comment

| Params | `commentId: string, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `{ id, deleted: true }` |
| Errors | `VERSION_CONFLICT`, `FORBIDDEN` |

Soft-deletes (blanks the body, sets `deletedAt`).

---

## Notebook pages

### friday_list_pages

| Params | `workspaceId: string, parentPageId?: string|null, includeArchived?: bool, limit?: 1..500 (default 200)` |
|---|---|
| Returns | `{ pages: Page[] }` (sorted by `position asc`) |
| Errors | `FORBIDDEN` |

### friday_get_page

| Params | `pageId?: string, workspaceId?: string, slug?: string` (one of `(pageId)` or `(workspaceId, slug)`) |
|---|---|
| Returns | `{ page: Page, referencedByTaskCount: number }` |
| Errors | `NOT_FOUND`, `BAD_INPUT`, `FORBIDDEN` |

### friday_search_pages

| Params | `workspaceId: string, query: string (1..), limit?: 1..200 (default 50)` |
|---|---|
| Returns | `{ pages: Page[] }` (sorted by `updatedAt desc`) |
| Errors | `FORBIDDEN` |

### friday_create_page

| Params | `workspaceId: string, parentPageId?: string|null, title?: string (default 'Untitled'), icon?: string, bodyMd?: string, slug?: string, prevPageId?: string|null, nextPageId?: string|null, idempotencyKey: string` |
|---|---|
| Returns | `Page` |
| Errors | `FORBIDDEN`, `DEPTH_EXCEEDED` (cap 10), `CYCLE`, `SLUG_TAKEN`, `PARENT_NOT_FOUND`, `PARENT_ARCHIVED` |

Slug is auto-uniqued under `(workspaceId, parentPageId)`. Position computed from `prevPageId` / `nextPageId` (midpoint); both null → end of bucket.

### friday_update_page

| Params | `pageId: string, title?: string, icon?: string|null, bodyMd?: string, slug?: string, archived?: bool, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `Page` (with a fresh `revisionNumber`) |
| Errors | `VERSION_CONFLICT`, `SLUG_TAKEN`, `FORBIDDEN`, `NOT_FOUND` |

Every PATCH snapshots a `page_revisions` row.

### friday_move_page

| Params | `pageId: string, parentPageId?: string|null, prevPageId?: string|null, nextPageId?: string|null, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `Page` |
| Errors | `VERSION_CONFLICT`, `CYCLE`, `DEPTH_EXCEEDED`, `PARENT_ARCHIVED`, `NOT_FOUND`, `FORBIDDEN` |

Cascades `depth` to descendants.

### friday_archive_page

| Params | `pageId: string, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `{ id, archived: true }` |
| Errors | `VERSION_CONFLICT`, `FORBIDDEN`, `NOT_FOUND` |

### friday_restore_page

| Params | `pageId: string, idempotencyKey: string` |
|---|---|
| Returns | `Page` |
| Errors | `NOT_FOUND`, `FORBIDDEN` |

### friday_delete_page

| Params | `pageId: string, expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `{ id, deleted: true }` |
| Errors | `VERSION_CONFLICT`, `FORBIDDEN`, `NOT_FOUND` |

**Hard-delete. Owner only. Confirm first.**

### friday_attach_task_to_page

| Params | `taskKey: string, workspaceId?: string, pageId: string, note?: string (max 200)` |
|---|---|
| Returns | `{ taskId, pageId }` |
| Errors | `NOT_FOUND`, `CROSS_WORKSPACE`, `PAGE_ARCHIVED`, `FORBIDDEN` |

Idempotent (no error on duplicate).

### friday_detach_task_from_page

| Params | `taskKey: string, workspaceId?: string, pageId: string` |
|---|---|
| Returns | `{ taskId, pageId }` |
| Errors | `NOT_FOUND`, `FORBIDDEN` |

---

## Workspace members

### friday_list_workspaces

| Params | none |
|---|---|
| Returns | `{ id, slug, name, ownerUserId, role }[]`, the workspaces this connection reaches |
| Errors | `FORBIDDEN` |

### friday_list_workspace_members

| Params | `workspaceId: string` |
|---|---|
| Returns | `{ userId, name, email, role, joinedAt }[]` |
| Errors | `FORBIDDEN` (missing `member:read`) |

### friday_invite_workspace_member

| Params | `workspaceId: string, email: string, role?: 'admin'|'member'|'viewer' (default 'member'), idempotencyKey: string` |
|---|---|
| Returns | `{ id, workspaceId, email, role, inviteUrl, expiresAt }` |
| Errors | `FORBIDDEN`, `INSUFFICIENT_ROLE` |

Friday may not email the link, so give `inviteUrl` to the user to send.

### friday_list_workspace_invites

| Params | `workspaceId: string` |
|---|---|
| Returns | the pending invites |
| Errors | `FORBIDDEN` (owners and admins only) |

### friday_revoke_workspace_invite

| Params | `workspaceId: string, inviteId: string, idempotencyKey: string` |
|---|---|
| Errors | `NOT_FOUND`, `FORBIDDEN` |

### friday_update_workspace_member

| Params | `workspaceId: string, userId: string, role: 'owner'|'admin'|'member'|'viewer', expectedVersion: 1, idempotencyKey: string` |
|---|---|
| Errors | `VERSION_CONFLICT` (when `expectedVersion` is not 1), `INSUFFICIENT_ROLE`, `LAST_OWNER` |

### friday_remove_workspace_member

| Params | `workspaceId: string, userId: string, idempotencyKey: string` |
|---|---|
| Returns | `{ workspaceId, userId, removed: true }` |
| Errors | `FORBIDDEN`, `LAST_OWNER` |

**Confirm first.** Owner only. Removes the person from every board of the workspace.

### friday_transfer_workspace_ownership

| Params | `workspaceId: string, userId: string, idempotencyKey: string` |
|---|---|
| Returns | `{ workspaceId, ownerUserId, previousOwnerRole: 'admin' }` |
| Errors | `FORBIDDEN` (needs `workspace:admin`) |

**Confirm first.** The caller becomes an admin, and only the new owner can give ownership back.

---

## Agents

### friday_list_agents

| Params | `workspaceId?: string` |
|---|---|
| Returns | the agents that can be tagged on a task: `id`, `name`, `kind`, `provider` and more |
| Errors | `FORBIDDEN` |

### friday_list_agent_tasks

| Params | `agentId?: string, workspaceId?: string, includeDone?: bool (default false), limit?: 1..200 (default 50)` |
|---|---|
| Returns | tasks and pages tagged to the agent. `work.order` says what to do. |
| Errors | `NOT_FOUND` (without `agentId`, when the connection is not an agent) |

When the work is done, report it in a comment on the task.

### friday_register_agent_queue

| Params | `teamId: string, board: string, channel: string, profile: string, actorId?: string, token?: string` |
|---|---|
| Returns | confirmation that Friday will put this agent's work on that queue |

Only when the user asks for it. `token` is a secret: never print it.

---

## Project members

### friday_list_project_members

| Params | `projectKey: string, workspaceId?: string` |
|---|---|
| Returns | `ProjectMember[]` |
| Errors | `FORBIDDEN`, `NOT_FOUND` |

### friday_add_project_member

| Params | `projectKey: string, workspaceId?: string, userId: string, role: 'lead'|'contributor'|'viewer', idempotencyKey: string` |
|---|---|
| Returns | `ProjectMember` |
| Errors | `NOT_A_MEMBER` (user not in workspace), `FORBIDDEN`, `NOT_FOUND` |

### friday_update_project_member

| Params | `projectKey: string, workspaceId?: string, userId: string, role: 'lead'|'contributor'|'viewer', expectedVersion: number, idempotencyKey: string` |
|---|---|
| Returns | `ProjectMember` |
| Errors | `VERSION_CONFLICT`, `FORBIDDEN`, `NOT_FOUND` |

### friday_remove_project_member

| Params | `projectKey: string, workspaceId?: string, userId: string, idempotencyKey: string` |
|---|---|
| Returns | `{ projectId, userId, removed: true }` |
| Errors | `FORBIDDEN`, `NOT_FOUND` |

**Confirm first.**

---

## Grouped tools

`friday_projects`, `friday_tasks`, `friday_comments`, `friday_pages`, `friday_labels`, `friday_sprints`, `friday_milestones` and `friday_members` do the same work as the tools above. Each takes `method` plus the arguments of the matching tool: `friday_tasks({ method: 'get', taskKey: 'FRIDAY-42' })`. `method: 'schema'` lists what every method takes. Permissions and confirmations are the same.

---

## Object shapes

The shapes below are returned (or expected) by the tools. Some answers carry extra fields, such as a link to open the item in Friday.

```ts
type Task = {
  id: string
  projectId: string
  key: string                  // e.g. "FRIDAY-123"
  parentTaskId: string | null
  columnId: string
  sprintId: string | null
  milestoneId: string | null
  title: string
  descriptionMd: string | null
  coverImage: string | null    // image on the card
  status: 'open'|'in_progress'|'in_review'|'done'|'blocked'|'cancelled'
  priority: 'low'|'medium'|'high'|'urgent'
  assigneeUserId: string | null
  reporterUserId: string
  storyPoints: number | null
  dueDate: string | null       // ISO
  startDate: string | null     // ISO
  position: number
  subtaskCount: number
  subtaskDoneCount: number
  // live state of the subtasks
  subtaskPendingCount?: number    // children still unfinished (open/in_progress/in_review/blocked)
  subtaskCancelledCount?: number  // children closed without delivery (cancelled/superseded)
  doneWithOpenChildren?: boolean  // the task is Done while subtaskPendingCount > 0
  version: number
  completedAt: string | null   // ISO
  createdAt: string            // ISO
  updatedAt: string            // ISO
  archivedAt: string | null    // ISO
}

type Project = {
  id: string
  workspaceId: string
  key: string                  // e.g. "FRIDAY"
  name: string
  description: string | null
  color: string | null         // #hex
  icon: string | null
  taskCounter: number
  version: number
  createdAt: string
  updatedAt: string
  archivedAt: string | null
}

type Sprint = {
  id: string
  projectId: string
  name: string
  goal: string | null
  startDate: string            // ISO
  endDate: string              // ISO
  status: 'planned'|'active'|'completed'|'cancelled'
  metrics: { total: number, completed: number, carryover: number, completedAt: string | null } | null
  version: number
}

type Milestone = {
  id: string
  projectId: string
  name: string
  description: string | null
  dueDate: string | null       // ISO
  status: 'planned'|'in_progress'|'completed'|'missed'
  color: string | null
  version: number
  archivedAt: string | null
}

type Label = {
  id: string
  workspaceId: string
  projectIds: string[]         // boards it is limited to; [] = every board
  name: string
  color: string                // #hex
  version: number
}

type Comment = {
  id: string
  taskId: string
  authorUserId: string
  bodyMd: string
  version: number
  createdAt: string
  updatedAt: string
  deletedAt: string | null
}

type Page = {
  id: string
  workspaceId: string
  parentPageId: string | null
  position: number
  depth: number
  slug: string
  title: string
  icon: string | null
  bodyMd: string | null
  isSearchable: boolean
  ownerUserId: string
  version: number
  revisionNumber: number
  archivedAt: string | null
  createdAt: string
  updatedAt: string
}

type ProjectMember = {
  projectId: string
  userId: string
  role: 'lead'|'contributor'|'viewer'
  createdAt: string
}
```
