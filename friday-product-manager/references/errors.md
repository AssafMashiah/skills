# Errors and recovery

Every MCP tool returns one of two shapes:

```json
{ "ok": true,  "data": { ... } }
{ "ok": false, "error": { "code": "...", "message": "...", "details": { ... } } }
```

The HTTP fallback (`/api/v1`) uses the same codes but in the envelope:

```json
{ "error": { "code": "...", "message": "...", "details": { ... } } }
```

with a status code in the response line (4xx for client errors, 5xx for server).

## Codes

| Code | Status | Meaning | Recovery |
|---|---|---|---|
| `UNAUTH` / `UNAUTHENTICATED` | 401 | Not signed in, or the token is missing or invalid. | Ask the user to connect Friday again, or to mint a new token at `/settings/tokens`. |
| `INVALID_TOKEN` | 401 | Token failed verification (wrong sig, expired, malformed). | Same as above. |
| `FORBIDDEN` / `INSUFFICIENT_SCOPE` | 403 | The connection or token is missing a permission the action needs. | Tell the user which one (`references/scopes.md`). **Do not retry.** |
| `INSUFFICIENT_ROLE` | 403 | User is a member but at the wrong role (e.g. `viewer` trying to write). | Cannot recover from this side — escalate to the user. |
| `NOT_A_MEMBER` | 403 | User isn't in the workspace. | They need to accept an invite first. |
| `NOT_FOUND` | 404 | Resource id or key doesn't exist. | `friday_list_*` / `friday_search` to locate; ask the user if still missing. |
| `WRONG_PROJECT` | 404 | id belongs to a different project than the URL says. | Refetch with the right project. |
| `VERSION_CONFLICT` | 409 | Your `expectedVersion` is stale — someone else wrote between your read and write. | `friday_get_*` again, retry with new version + **same `idempotencyKey`**. |
| `INVALID_TASK_KEY` / `INVALID_PROJECT_KEY` | 400 | Key format wrong. | Project keys are 2-6 uppercase chars; task keys are `KEY-N`. |
| `INVALID_CURSOR` | 400 | Bad pagination cursor. | Drop the cursor and re-request. |
| `INVALID_DATES` | 400 | `endDate <= startDate` (sprints) or `dueDate < startDate` (tasks). | Swap them. |
| `INVALID_STATUS` | 400 | Trying to transition a sprint out of an incompatible state (e.g. `completed` → `active`). | Pick the right tool (`friday_start_sprint`, `friday_complete_sprint`). |
| `LABEL_EXISTS` / `KEY_TAKEN` / `SLUG_TAKEN` | 409 | Uniqueness violation. | Pick a different name/slug/key, or fetch the existing row. `KEY_TAKEN` is scoped to the workspace the board is created in. |
| `AMBIGUOUS_PROJECT_KEY` | 409 | The key names more than one board you can reach — a board key is unique per workspace, not across the database. | `details.candidates` lists them. Repeat the call with `workspaceId` to say which workspace you mean. |
| `CYCLE` | 409 | Page parent would create a loop. | Repick `parentPageId` so the new node is not under itself. |
| `DEPTH_EXCEEDED` | 409 | Page hierarchy would exceed depth 10 (or task depth 2). | Move it under a shallower parent. |
| `NO_COLUMN` / `COLUMN_NOT_EMPTY` | 400 / 409 | Board state error. | `friday_list_columns` to find valid columns. |
| `LAST_OWNER` | 409 | Removing the last workspace owner. | Promote someone else first. |
| `CROSS_WORKSPACE` | 409 | Task and page live in different workspaces. | Move one or pick a target in the same workspace. |
| `PARENT_NOT_FOUND` / `PARENT_ARCHIVED` | 400 / 409 | Page parent id doesn't exist or is archived. | Repick the parent. |
| `PAGE_ARCHIVED` | 409 | Cannot attach a task to an archived page. | Restore or use a different page. |
| `RATE_LIMITED` | 429 | Over the per-minute token cap (default 60/min). | Honor `Retry-After` header; back off and retry. |
| `DAILY_LIMIT_REACHED` | 429 | A view-only person used today's 30 calls. | Do not retry. Tell the user it resets at 00:00 UTC. |
| `PLAN_LIMIT` | 402 | The workspace has no room for another board or page. | Do not retry. Archive one, or an owner upgrades under Billing. |
| `PLAN_ENDED` | 402 | The subscription ended, so the workspace is read-only. | Do not retry. An owner can renew under Billing. |
| `APPROVAL_REQUIRED` | 403 | A workspace reviews agent changes, and this one touches several workspaces. | A person has to make it in Friday. |
| `UPLOAD_MISSING` | 409 | Attachment presign expired or upload never finalised. | Re-presign and retry. |
| `GONE` | 410 | Resource was soft-deleted or R2 object expired. | Refetch from `/me/archive`. |
| `EMPTY` / `BAD_REQUEST` / `MISSING_QUERY` | 400 | Bad input. | Inspect `details` for the failing field. |
| `EXPIRED` / `ALREADY_ACCEPTED` | 410 / 409 | Invite state. | Ask the user for a fresh invite. |
| `CONFIG_ERROR` / `INTERNAL` | 500 | Server misconfiguration. | Don't retry; surface to the user. |

## Recovery recipes

### VERSION_CONFLICT on update / move / archive / delete

```ts
// 1. Re-fetch with the read tool.
const fresh = await friday_get_task({ taskKey: 'FRIDAY-42' })
// 2. Retry the write with the new version + SAME idempotencyKey.
const updated = await friday_update_task({
  taskKey: 'FRIDAY-42',
  expectedVersion: fresh.version,
  priority: 'urgent',
  idempotencyKey: 'mk-2025-04-FRIDAY-42-prio-urgent',  // reuse
})
// 3. If it conflicts twice in a row, stop and ask the user —
//    someone else is editing actively.
```

### RATE_LIMITED

The response carries a `Retry-After` header (seconds). Sleep that long, then retry the same call with the same `idempotencyKey` — the server replays the cached response if the first attempt already landed, or runs the operation if it didn't.

### FORBIDDEN on a scope-gated tool

Don't retry. With an API token, ask the user to mint one with the scope you need. With a connection made by signing in, the person's role in that workspace is the limit, and an owner has to change it. The scope you need is the one shown in the error message:

```
"Token is missing permission: page:write"
```

The screen that creates tokens lets the user pick permissions one by one.

### CROSS_WORKSPACE

You tried to attach a task in workspace A to a page in workspace B. This is a hard rule; the only fixes are:
- Move the task to a project in workspace B.
- Or pick a page in workspace A.

### CYCLE / DEPTH_EXCEEDED on pages

Re-walk the page tree (`friday_list_pages` recursively, or call `friday_get_page` on the candidate parent to inspect its `parentPageId`). Pick a parent whose ancestry doesn't include the page you're moving, and whose depth + 1 ≤ 10.

### Subtask depth cap

Tasks cap at depth 2: a top-level task and its subtasks. `friday_create_subtask` returns `DEPTH_EXCEEDED` if the parent is itself a subtask. Create it under the top-level parent instead.

### NOT_FOUND after a rename or archive

If the user just renamed or archived the resource, your cached key/id is stale. `friday_list_*` or `friday_search` to re-locate. Don't auto-retry — confirm with the user.
