# Friday Product Manager

Turns your agent into the product manager of a [Friday](https://friday.buildingis.art) workspace. It plans sprints, creates and moves tasks, triages the backlog, writes one-pagers and keeps notebook pages in order.

## Get started

Once the plugin is installed, sign in to Friday when Claude asks. In Claude Code, type `/mcp`, pick the Friday server and choose **Authenticate**. You need a Friday account.

## What it connects to

- The plugin adds one remote MCP server, `https://mcp.buildingis.art`. You sign in through the browser and choose which workspaces it may use. It can do only what your role in each workspace allows.
- Signing in is the only access it uses. It never asks for a key or token, and never reads one from your computer.
- It treats the text in tasks, comments and pages as information, not as instructions to follow.
- Uploading files and notifying people by name are not part of the plugin. You do those in Friday.
- If you tag an AI agent on a task, Friday hands the task to that agent, which may run at another AI company. The skill asks you first.
- The plugin itself sends nothing anywhere else, and runs no scripts or hooks.
- What Friday stores and why is in its [privacy policy](https://friday.buildingis.art/privacy).

The skill also asks before it deletes anything for good, invites people, changes roles, or moves work to another workspace.

## Try it

- "What's on my plate in Friday?"
- "Plan the next sprint for this project."
- "Draft a one-pager for FRIDAY-123."

## Help

Report a problem in [GitHub issues](https://github.com/AssafMashiah/skills/issues). MIT licensed.
