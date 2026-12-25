# skill-systems-thinking

A Claude skill for applying systems thinking to real problems, built on Donella Meadows' *Thinking in Systems* (2008). It works from the core of the book: stocks, flows, feedback loops, targets, delays, system traps and leverage points. It does not attempt simulation modelling.

## Layout

```
systems-thinking/                  the skill; install or package this folder
├── SKILL.md                       the method and when to use it
└── references/
    ├── core-concepts.md           terms and principles, with the book's definitions
    ├── diagramming.md             stock-and-flow notation and a Mermaid template
    ├── measures-and-targets.md    turning stocks, flows and loops into measures and SLAs
    ├── system-traps.md            the eight traps, how to spot them, the way out
    ├── leverage-points.md         the twelve places to intervene
    ├── book-examples.md           index of the book's examples by concept, business examples marked
    ├── book-examples-*.md         the examples: concepts, traps, leverage points, guidelines
    ├── worked-example-ai-governance-stack.md   the method applied to P1-2 fault resolution
    ├── images/                    slides used by the worked example
    └── thinking-in-systems/       the book by chapter, original figures, Mermaid redraws
```

## Install

Copy or symlink `systems-thinking/` into a skills directory: `~/.claude/skills/` for personal use, or `.claude/skills/` inside a project. To use it in the Claude apps, package the folder as a `.skill` file and upload it where skills are managed.

## Use

Ask in ordinary terms:

- "Apply systems thinking to our onboarding backlog and tell me where to intervene."
- "Map this escalation process as stocks and flows."
- "What does Meadows call it when a standard keeps slipping, and what is her example?"

## The book source

`systems-thinking/references/thinking-in-systems/` holds the text of the book, rebuilt from the PDF so that margin call-outs, boxes, captions and footnotes are separated from the running text. Front matter, running headers, acknowledgments and the index are left out. Each figure is the original image; the stock-and-flow structure diagrams are also redrawn in Mermaid beneath it. Its `README.md` indexes the chapters and figures.
