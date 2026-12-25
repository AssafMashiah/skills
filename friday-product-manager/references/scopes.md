# Connecting, scopes and tokens

## Sign in (recommended)

```bash
claude mcp add --transport http friday https://mcp.buildingis.art
```

In Claude Code, type `/mcp`, pick `friday` and then **Authenticate**. Friday opens in the browser: the user signs in, ticks the workspaces and approves. The connection may do what the person's role allows in each of those workspaces. To reach more workspaces later, connect again and tick them all.

Other apps (Claude, ChatGPT, Cursor, VS Code, Codex, Gemini CLI and more) have their steps in Friday under **Settings → Connectors**.

## Personal key

For apps that cannot sign in, the user creates a personal key under **Settings → Connectors**. It has a member's permissions, without deleting, and lasts a year.

## API token

For scripts, the HTTP fallback, or exact permissions.

The Friday API token (`frdy_…`) carries an `ApiTokenScope[]` array. Each entry is one of:

```ts
{ kind: 'all-workspaces', role: 'owner' | 'admin' | 'member' | 'viewer' }
{ kind: 'workspace',      workspaceId: string, role: <WorkspaceRole> }
{ kind: 'project',        projectId: string, role: 'lead' | 'contributor' | 'viewer' }
{ kind: 'allow',          permissions: string[] }
{ kind: 'deny',           permissions: string[] }   // wins over allow
{ kind: 'rate',           perMinute: number }       // 1..1000, default 60
```

You need a *resource-scope* (`all-workspaces` / `workspace` / `project`) AND an `allow` permission that matches the action AND no `deny` that matches. The person's own role in each workspace still limits the token.

### Permissions

```
workspace:read, workspace:write, workspace:admin
project:read, project:write, project:admin
task:read, task:write, task:delete
comment:read, comment:write
sprint:read, sprint:write
label:read, label:write
member:read, member:write
page:read, page:write, page:delete
```

### Recommended scopes for this skill

```json
{
  "name": "Friday Product Manager",
  "scopes": [
    { "kind": "all-workspaces", "role": "member" },
    {
      "kind": "allow",
      "permissions": [
        "task:read", "task:write",
        "comment:read", "comment:write",
        "sprint:read", "sprint:write",
        "label:read", "label:write",
        "project:read", "project:write",
        "workspace:read", "member:read",
        "page:read", "page:write"
      ]
    },
    { "kind": "rate", "perMinute": 60 }
  ]
}
```

This leaves out what most work does not need. Add a permission only for a job that calls for it: `workspace:write` to create workspaces and boards or move them, `project:admin` to archive a board, `member:write` to invite and manage people, `task:delete` and `page:delete` to hard-delete, `workspace:admin` to hand over a workspace. Creating boards and pages also needs an `admin` or `owner` role in the scope, and in the workspace.

### Minting a token

The agent must **never** mint a token. Tell the user to:

1. Visit `https://friday.buildingis.art/settings/tokens`.
2. Name the token `Friday Product Manager` (or similar) and pick the permissions above.
3. Create it and copy the `frdy_…` token. It's shown once.

Keep it in a secret manager. Never commit it.

### Using a key or token with the MCP server

Add to `~/.claude.json` (Claude Code) or `.mcp.json` (project-scoped):

```json
{
  "mcpServers": {
    "friday": {
      "type": "http",
      "url": "https://mcp.buildingis.art",
      "headers": { "Authorization": "Bearer ${FRIDAY_API_TOKEN}" }
    }
  }
}
```

Set `FRIDAY_API_TOKEN` in the shell (or `.envrc`) so the interpolation resolves at startup.

For Claude Code specifically, the recommended pattern is to put the token in the environment and reference it via `${FRIDAY_API_TOKEN}` so the secret never lands in source-controlled config.

## Verifying the setup

After configuration, in a fresh Claude Code session:

> who am I on Friday

< friday_whoami
> { userId, tokenName, scopes: [...], ratePerMinute, agent, agents }

If it fails with `UNAUTH`, sign in again, or check that `FRIDAY_API_TOKEN` is set and the token was not revoked.

## Rotating

If the user asks to rotate:

1. Mint a new token with the same scopes (Settings → API tokens).
2. Replace `FRIDAY_API_TOKEN` everywhere it's set.
3. Restart the agent host.
4. Revoke the old token.

## Revoking

If a token is compromised, the user revokes at `https://friday.buildingis.art/settings/tokens` (the trash icon). Revocation is immediate.
