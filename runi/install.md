# Install the skills

Choose the app you use. If you are new to this, use the Claude app.

## Claude app

1. [Download the coach](https://github.com/AssafMashiah/skills/releases/latest/download/startup-project-coach.zip).
2. Upload the zip in Claude. [Claude's help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude) shows where.

The [latest release](https://github.com/AssafMashiah/skills/releases/latest) has a zip for every other skill. To use ChatGPT or Gemini instead, follow [these steps](../README.md#claude-chatgpt-and-gemini-apps).

## Claude Code

This installs the coach and the other founder skills together:

```bash
claude plugin marketplace add AssafMashiah/skills
claude plugin install buildingisart-playbook@buildingisart
```

Make a folder for your project and open Claude Code inside it, so the coach can keep your project record there.

## Other agents

The installer asks which skills you want and which agent to add them to:

```bash
npx skills add AssafMashiah/skills
```

## Check that it works

Start a new conversation and paste this:

```text
We have a startup project. Where do we begin?
```

The coach should ask about the need and the people who have it. If it starts listing app features, the skill is not active, so go through the steps again.

---

Previous: [Home](README.md) · Next: [The coach](coach.md)
