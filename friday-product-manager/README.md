# Friday Product Manager

Turns your agent into the product manager of a [Friday](https://friday.buildingis.art) workspace. It plans sprints, creates and moves tasks, triages the backlog, writes one-pagers and keeps notebook pages in order.

## Install in Claude Code

```bash
claude plugin marketplace add AssafMashiah/skills
claude plugin install friday-product-manager@buildingisart
```

Then type `/mcp`, pick the Friday server and choose **Authenticate**. You need a Friday account.

## What it connects to

- The plugin adds one remote MCP server, `https://mcp.buildingis.art`. You sign in through the browser and choose which workspaces it may use. It can do only what your role in each workspace allows.
- It never reads a key or token from your computer. Uploading files and posting comments that notify people are not tools yet: you add images and mentions in Friday, and for the rest your agent writes the API request for you to run with your own token.
- Nothing is sent anywhere else, and the plugin runs no scripts or hooks.
- What Friday stores and why is in its [privacy policy](https://friday.buildingis.art/privacy).

The skill asks before it deletes anything for good.

## Try it

- "What's on my plate in Friday?"
- "Plan the next sprint for this project."
- "Draft a one-pager for FRIDAY-123."

## Help

Report a problem in [GitHub issues](https://github.com/AssafMashiah/skills/issues). MIT licensed.
