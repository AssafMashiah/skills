# HTTP fallback

A small number of operations are not yet exposed as MCP tools. Use the REST API directly. It needs an API token (`references/scopes.md`); a connection made by signing in does not give you one. Auth: `Authorization: Bearer ${FRIDAY_API_TOKEN}`. Base URL `https://friday.buildingis.art/api/v1`. Every write takes `Idempotency-Key`; every update takes `?version=N` (409 on mismatch).

**Default to MCP tools first.** Only reach for HTTP when the operation is missing from `references/tools.md`.

## Images in a description, comment or page

One request. The image belongs to the task (its comments included) or page:

```bash
curl -X POST https://friday.buildingis.art/api/v1/tasks/<taskId>/images \
  -H "Authorization: Bearer ${FRIDAY_API_TOKEN}" \
  -F file=@screenshot.png
```

Use `/pages/<pageId>/images` for a page. The response is `{ "data": { "url": "/api/v1/tasks/<taskId>/images/<name>.png" } }`. Put that address in the markdown body as `![what it shows](<url>)`. A `GET` on it returns the image.

PNG, JPEG, GIF or WebP, up to 10 MB. Needs `task:write` or `page:write`.

### The image on a task's card

Upload the image to the task as above, then set the address as the task's `coverImage`, with `friday_update_task` or:

```bash
curl -X PATCH "https://friday.buildingis.art/api/v1/tasks/<taskId>?version=<N>" \
  -H "Authorization: Bearer ${FRIDAY_API_TOKEN}" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{"coverImage":"/api/v1/tasks/<taskId>/images/<name>.png"}'
```

Only an image uploaded to the same task is accepted (400 otherwise). `null` removes it from the card. A board loads the image of every card, so shrink photos to about 1600 px first.

## A comment that notifies people

`friday_create_comment` has no mentions. Over HTTP, the people in `mentions` get a notification and start to follow the task. Find their ids with `friday_list_workspace_members`.

```bash
curl -X POST https://friday.buildingis.art/api/v1/tasks/<taskId>/comments \
  -H "Authorization: Bearer ${FRIDAY_API_TOKEN}" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{"bodyMd":"Can you take a look?","mentions":["<userId>"]}'
```

## Attachments

Three-step upload to R2.

### 1. Presign

```bash
curl -X POST https://friday.buildingis.art/api/v1/tasks/<taskId>/attachments/presign \
  -H "Authorization: Bearer ${FRIDAY_API_TOKEN}" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{"filename":"design.png","mime":"image/png","size":12345,"sha256":"<hex>"}'
```

Response:

```json
{
  "data": {
    "uploadUrl": "/api/v1/attachments/upload/<r2Key>?mime=image%2Fpng",
    "r2Key": "<r2Key>",
    "method": "PUT",
    "headers": { "Content-Type": "image/png", "X-Friday-Sha256": "<hex>" }
  }
}
```

### 2. Upload bytes

```bash
curl -X PUT "https://friday.buildingis.art<uploadUrl>" \
  -H "Authorization: Bearer ${FRIDAY_API_TOKEN}" \
  -H "Content-Type: image/png" \
  -H "X-Friday-Sha256: <hex>" \
  --data-binary @design.png
```

### 3. Finalize

```bash
curl -X POST https://friday.buildingis.art/api/v1/tasks/<taskId>/attachments \
  -H "Authorization: Bearer ${FRIDAY_API_TOKEN}" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{"filename":"design.png","mime":"image/png","size":12345,"sha256":"<hex>","r2Key":"<r2Key>"}'
```

Constraints:
- `size` ≤ 50 MB.
- `sha256` must match the uploaded bytes.

## Listing / downloading

- `GET /tasks/<taskId>/attachments` — list.
- `GET /attachments/<attachmentId>/download` — download (sends `Content-Disposition: attachment`).

## Activity

Read-only, paginated.

- `GET /workspaces/<wsId>/activity?cursor=&limit=` (≤ 200)
- `GET /projects/<pId>/activity?cursor=&limit=`
- `GET /tasks/<tId>/activity?cursor=&limit=`

## Search

```bash
curl "https://friday.buildingis.art/api/v1/search?q=login&workspace_id=<wsId>&limit=50" \
  -H "Authorization: Bearer ${FRIDAY_API_TOKEN}"
```

## Notifications

- `GET /me/notifications?unread=true&limit=50`
- `POST /me/notifications/<id>/read`
- `POST /me/notifications/read-all`

## What is NOT in the fallback list

If a user asks for an action that's not in `references/tools.md` and not above, the answer is "this skill doesn't support that yet." Don't try to improvise with undocumented endpoints — it usually results in `NOT_FOUND` or `FORBIDDEN` and confuses the user.
