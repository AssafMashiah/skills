# HTTP fallback

A small number of operations are not MCP tools yet. People do most of them in Friday itself; the REST API covers all of them.

**Default to MCP tools first.** When the operation is missing from `references/tools.md`:

1. For an image or a comment that notifies people, send the user to the task or page in Friday. That is the quickest way.
2. For any other file, or if they want to script it, write the request for them from the details below, with `YOUR_API_KEY` where their API token goes. They run it themselves.

The API needs an API token (`references/scopes.md`); a connection made by signing in does not give one. **Don't look for a token on the user's machine, and don't ask them to paste one into the chat.**

Every request:

- Base URL: `https://friday.buildingis.art/api/v1`
- Header: `Authorization: Bearer YOUR_API_KEY`
- Writes with a JSON body also take `Idempotency-Key`, a new unique value for each operation.
- Updates take `?version=N` (409 on mismatch).

## Images in a description, comment or page

One request. The image belongs to the task (its comments included) or page:

`POST /tasks/<taskId>/images`, as `multipart/form-data` with the image in the field `file`.

Use `/pages/<pageId>/images` for a page. The response is `{ "data": { "url": "/api/v1/tasks/<taskId>/images/<name>.png" } }`. Put that address in the markdown body as `![what it shows](<url>)`. A `GET` on it returns the image.

PNG, JPEG, GIF or WebP, up to 10 MB. Needs `task:write` or `page:write`.

### The image on a task's card

Upload the image to the task as above, then set the address as the task's `coverImage`, with `friday_update_task`, or over HTTP:

`PATCH /tasks/<taskId>?version=<N>`

```json
{ "coverImage": "/api/v1/tasks/<taskId>/images/<name>.png" }
```

Only an image uploaded to the same task is accepted (400 otherwise). `null` removes it from the card. A board loads the image of every card, so shrink photos to about 1600 px first.

## A comment that notifies people

`friday_create_comment` has no mentions. Over HTTP, the people in `mentions` get a notification and start to follow the task. Find their ids with `friday_list_workspace_members`.

`POST /tasks/<taskId>/comments`

```json
{ "bodyMd": "Can you take a look?", "mentions": ["<userId>"] }
```

## Attachments

Three-step upload to R2.

### 1. Presign

`POST /tasks/<taskId>/attachments/presign`

```json
{ "filename": "design.png", "mime": "image/png", "size": 12345, "sha256": "<hex>" }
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

`PUT` the file itself to `uploadUrl`, on `https://friday.buildingis.art`, with the `headers` from the response and the `Authorization` header.

### 3. Finalize

`POST /tasks/<taskId>/attachments`

```json
{ "filename": "design.png", "mime": "image/png", "size": 12345, "sha256": "<hex>", "r2Key": "<r2Key>" }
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

`GET /search?q=login&workspace_id=<wsId>&limit=50`

## Notifications

- `GET /me/notifications?unread=true&limit=50`
- `POST /me/notifications/<id>/read`
- `POST /me/notifications/read-all`

## What is NOT in the fallback list

If a user asks for an action that's not in `references/tools.md` and not above, the answer is "this skill doesn't support that yet." Don't try to improvise with undocumented endpoints — it usually results in `NOT_FOUND` or `FORBIDDEN` and confuses the user.
