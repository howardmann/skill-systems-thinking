# skill-systems-thinking

An agent skill for applying systems thinking to real problems. It gives the agent a vocabulary (stocks, flows, targets, the gap, signals, decision points, feedback loops, traps and leverage points) and leaves the thinking to the agent. It began with Donella Meadows' *Thinking in Systems* (2008), which is included as a source.

The repository is also a plugin marketplace, so the skill installs and updates from GitHub on Claude, ChatGPT and Codex.

## Layout

```
.claude-plugin/marketplace.json      marketplace manifest for Claude
.agents/plugins/marketplace.json     marketplace manifest for ChatGPT and Codex
plugins/systems-thinking/            the plugin, with a manifest for each
└── skills/systems-thinking/         the skill; its SKILL.md says what each file is for
AGENTS.md                            rules for anyone editing the repository
```

## Install

Add the marketplace once and the skill updates from GitHub. Marketplaces read the repository's default branch.

**Claude (chat, Cowork, Claude Code on the web).** In claude.ai open Customize, then Plugins, choose Add, then Add marketplace, and enter `howardmann/skill-systems-thinking`. The repository is private, so GitHub has to be connected and the Claude GitHub App given access to it. Install `systems-thinking` and turn on Sync automatically for the marketplace.

**Claude Code (terminal and desktop app).**

```
/plugin marketplace add howardmann/skill-systems-thinking
/plugin install systems-thinking@systems-thinking-skills
```

Git must be able to read the private repository without prompting, for example after `gh auth login` and `gh auth setup-git`. Turn on auto-update for the marketplace under `/plugin`, Marketplaces.

**ChatGPT workspace.** A workspace admin opens the Admin Console, then Plugins, chooses Add, then Import marketplace, and enters `https://github.com/howardmann/skill-systems-thinking`.

**Codex CLI.** `codex plugin marketplace add howardmann/skill-systems-thinking`

**Any other agent.** Copy or symlink `plugins/systems-thinking/skills/systems-thinking/` into the skills directory the agent reads, or point the agent at that folder's `SKILL.md`.

## Releasing a change

Both plugin manifests carry the same `version`:

- `plugins/systems-thinking/.claude-plugin/plugin.json`
- `plugins/systems-thinking/.codex-plugin/plugin.json`

Raise it in both, to the same value, in every change merged to `main`. The version says which release the repository holds and which one an install is on, and it is what makes the update arrive: Claude delivers a change only when the version differs, and Codex stores installs by version.

Raise the last number for a correction, the middle one for new or changed guidance, and the first for a change to the elements or the layout.

| Where | How it updates |
|---|---|
| Claude chat, Cowork, cloud sessions | Sync automatically, or Check for updates on the marketplace |
| Claude Code | Auto-update if turned on, or `/plugin marketplace update systems-thinking-skills`; a running session then needs `/reload-plugins` |
| ChatGPT workspace | Daily sync, or Sync now on the marketplace |
| Codex CLI | `codex plugin marketplace upgrade systems-thinking-skills` |

## Use

Ask in ordinary terms:

- "Apply systems thinking to our onboarding backlog and tell me where to intervene."
- "Map this escalation process as stocks and flows."
- "What does Meadows call it when a standard keeps slipping, and what is her example?"
