# skill-systems-thinking

An agent skill for applying systems thinking to real problems, built on Donella Meadows' *Thinking in Systems* (2008). It gives the agent a way of seeing (stocks, flows, feedback loops, goals, delays, traps and leverage points) and the reference material to apply it with judgement. It is a framework, not a procedure: it prescribes no fixed steps and no fixed output.

## Layout

```
.claude-plugin/marketplace.json        marketplace manifest for Claude
.agents/plugins/marketplace.json       marketplace manifest for ChatGPT and Codex
plugins/systems-thinking/              the plugin
├── .claude-plugin/plugin.json         plugin manifest for Claude
├── .codex-plugin/plugin.json          plugin manifest for ChatGPT and Codex
└── skills/systems-thinking/           the skill
    ├── SKILL.md                       the framework, and how to use the files below
    ├── core-concepts.md               read first: terms, the feedback loop test, the principles
    ├── diagram-elements.md            read first: the six elements, the gap as a signal, the Mermaid for each
    └── references/                    supporting material, opened as needed
        ├── measures-and-targets.md    turning stocks, flows and loops into measures and SLAs
        ├── system-traps.md            the eight traps, how to spot them, the way out
        ├── leverage-points.md         the twelve places to intervene
        ├── book-examples.md           index of the book's examples by concept, business examples marked
        ├── book-examples-*.md         the examples: concepts, traps, leverage points, guidelines
        ├── worked-example-ai-governance-stack.md   the method applied to P1-2 fault resolution
        ├── images/                    the element legend and two example diagrams, with SVG sources
        └── thinking-in-systems/       the book by chapter, original figures, Mermaid redraws
```

## Install

The repository is a plugin marketplace. Add it once and the skill updates from GitHub; nothing is downloaded or uploaded by hand. Marketplaces read the repository's default branch, so changes reach users when they land there.

**Claude (chat, Cowork, Claude Code on the web).** In claude.ai open Customize, then Plugins, choose Add, then Add marketplace, and enter `howardmann/skill-systems-thinking`. The repository is private, so GitHub has to be connected and the Claude GitHub App given access to it. Then install `systems-thinking` from the marketplace, and turn on Sync automatically for the marketplace; Check for updates pulls the latest at once.

**Claude Code (terminal and desktop app).**

```
/plugin marketplace add howardmann/skill-systems-thinking
/plugin install systems-thinking@systems-thinking-skills
```

Or in one step: `/plugin install systems-thinking --marketplace howardmann/skill-systems-thinking`. Git must be able to read the private repository without prompting, for example after `gh auth login` and `gh auth setup-git`. To receive updates without asking, open `/plugin`, go to Marketplaces, select `systems-thinking-skills` and turn on auto-update. To update by hand, run `/plugin marketplace update systems-thinking-skills`.

**ChatGPT workspace.** A workspace admin opens the Admin Console, then Plugins, chooses Add, then Import marketplace, and enters `https://github.com/howardmann/skill-systems-thinking`. Imported marketplaces sync daily, and Sync now on the marketplace's page forces one.

**Codex CLI.**

```
codex plugin marketplace add howardmann/skill-systems-thinking
codex plugin marketplace upgrade systems-thinking-skills
```

**Any other agent.** Copy or symlink `plugins/systems-thinking/skills/systems-thinking/` into the skills directory the agent reads, for example `.agents/skills/` inside a project. An agent without skill support can be pointed at that folder's `SKILL.md`; every other file is reached from there by relative path.

## Releasing a change

Installs follow the repository's default branch. What a change needs depends on who is reading it:

- **Claude needs nothing beyond the commit.** The Claude manifest sets no `version`, so every commit counts as a new version and reaches users on their next sync. Leave it unset: with a `version` in `plugins/systems-thinking/.claude-plugin/plugin.json` or in the plugin's marketplace entry, users stay on the old copy until that value is raised. `claude plugin validate` warns that the version is missing, and that warning is expected.
- **For ChatGPT and Codex, raise `version` in `plugins/systems-thinking/.codex-plugin/plugin.json` in the same commit**, for example `1.0.0` to `1.0.1`. OpenAI's documentation does not say whether a sync picks up a change when the version is unchanged, and Codex stores installed plugins in a folder named by version, so raising it is the safe habit.

When the change arrives:

| Where | How it updates |
|---|---|
| Claude chat, Cowork, cloud sessions | Sync automatically, or Check for updates on the marketplace |
| Claude Code | Auto-update if turned on for the marketplace, or `/plugin marketplace update systems-thinking-skills`; a running session then needs `/reload-plugins` |
| ChatGPT workspace | Daily sync, or Sync now on the marketplace |
| Codex CLI | `codex plugin marketplace upgrade systems-thinking-skills` |

## Use

Ask in ordinary terms:

- "Apply systems thinking to our onboarding backlog and tell me where to intervene."
- "Map this escalation process as stocks and flows."
- "What does Meadows call it when a standard keeps slipping, and what is her example?"

## The book source

`plugins/systems-thinking/skills/systems-thinking/references/thinking-in-systems/` holds the text of the book, rebuilt from the PDF so that margin call-outs, boxes, captions and footnotes are separated from the running text. Front matter, running headers, acknowledgments and the index are left out. Each figure is the original image; the stock-and-flow structure diagrams are also redrawn in Mermaid beneath it. Its `README.md` indexes the chapters and figures.
