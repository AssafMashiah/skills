# Access and roles

## Connecting

The user signs in to Friday in the browser and picks the workspaces this connection may use. In Claude Code, that is `/mcp`, then `friday`, then **Authenticate**. The user does this. No key or token is involved.

Never ask for a key, token or password, never look for one on the user's machine, and never pass one to a Friday tool.

To reach a workspace that is missing, the user connects again and ticks it.

## What the connection may do

The person's role in each workspace decides:

| Role | Can do |
|---|---|
| Viewer | Read only, up to 30 calls a day |
| Member (a *contributor* in Friday's screens) | Edit tasks, comments, labels, sprints and the text of pages |
| Admin | Also create boards and pages, and manage people |
| Owner | Also delete for good and hand over the workspace |

`friday_whoami` shows who is connected and what the connection allows.

## When access is missing

On `FORBIDDEN`, `INSUFFICIENT_SCOPE` or `INSUFFICIENT_ROLE`, say which permission or role the action needs, and stop. An owner of the workspace can change the person's role. Don't retry or look for another way in.

## Disconnecting

The user removes the connection in Friday, under **Settings → Connectors**.
