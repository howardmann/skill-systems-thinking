# skill-systems-thinking

An agent skill for applying systems thinking to real problems, built on Donella Meadows' *Thinking in Systems* (2008). It gives the agent a way of seeing (stocks, flows, feedback loops, goals, delays, traps and leverage points) and the reference material to apply it with judgement. It is a framework, not a procedure: it prescribes no fixed steps and no fixed output.

## Layout

```
systems-thinking/                  the skill; install or package this folder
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

The skill is a folder holding a `SKILL.md`, two core guides the agent reads first, and reference files it loads on demand. Copy or symlink `systems-thinking/` into the skills directory your agent reads, for example `.agents/skills/` inside a project. An agent without skill support can be pointed at `systems-thinking/SKILL.md` directly; every other file is reached from there by relative path.

## Use

Ask in ordinary terms:

- "Apply systems thinking to our onboarding backlog and tell me where to intervene."
- "Map this escalation process as stocks and flows."
- "What does Meadows call it when a standard keeps slipping, and what is her example?"

## The book source

`systems-thinking/references/thinking-in-systems/` holds the text of the book, rebuilt from the PDF so that margin call-outs, boxes, captions and footnotes are separated from the running text. Front matter, running headers, acknowledgments and the index are left out. Each figure is the original image; the stock-and-flow structure diagrams are also redrawn in Mermaid beneath it. Its `README.md` indexes the chapters and figures.
