# skill-systems-thinking

A Claude skill for applying systems thinking to real problems, built on Donella Meadows' *Thinking in Systems* (2008). It works from the core of the book: stocks, flows, feedback loops, targets, delays, system traps and leverage points. It does not attempt simulation modelling.

## Layout

```
systems-thinking/                  the skill (this folder is what gets installed or packaged)
├── SKILL.md                       the method and when to use it
├── references/
│   ├── core-concepts.md           terms and principles, with verbatim definitions
│   ├── diagramming.md             stock-and-flow notation and a Mermaid template
│   ├── measures-and-targets.md    turning stocks, flows and loops into measures and SLAs
│   ├── system-traps.md            the eight traps, how to spot them, the way out
│   ├── leverage-points.md         the twelve places to intervene
│   ├── book-examples.md           index of the book's examples by concept, business examples marked
│   ├── book-examples-*.md         the examples themselves: concepts, traps, leverage points, guidelines
│   ├── worked-example-ai-governance-stack.md   the method applied to P1-2 fault resolution
│   ├── images/                    slides used by the worked example
│   └── thinking-in-systems/       full book text by chapter, original figures, Mermaid redraws
└── evals/                         test cases: a prompt, the expected outcome and graders for each
tests/
└── verify_quotes.py               checks every quotation in the guides against the book text
```

## Using the skill

Copy or symlink `systems-thinking/` into a skills directory (`~/.claude/skills/` for personal use, `.claude/skills/` inside a project), or package that folder as a `.skill` file and upload it where skills are managed.

Then ask for it in ordinary terms: "apply systems thinking to our onboarding backlog", "map this as stocks and flows", "what does Meadows say about drift to low performance".

## Testing

```bash
python3 tests/verify_quotes.py
```

Every passage in curly quotes in `SKILL.md` and `references/*.md`, and every `*Quote:*` entry in the book-examples files, must appear verbatim in `references/thinking-in-systems/`. Run this after editing the guides.

The cases in `systems-thinking/evals/` each hold a realistic prompt (`prompt.md`), what a good answer looks like (`case.yaml`) and one checkable statement per file in `graders/`. With Claude Code 2.1.269 or later they can be run from the skill folder, with and without the skill:

```bash
cd systems-thinking && claude plugin eval . --allow-tools Write,Edit,Bash
```

## The book source

`systems-thinking/references/thinking-in-systems/` holds the text of the book, rebuilt from the PDF so that margin call-outs, boxes, captions and footnotes are separated from the running text. Front matter, running headers, acknowledgments and the index are removed. Each figure is the original image; the stock-and-flow structure diagrams are also redrawn in Mermaid beneath it.

The book is copyrighted. This repository is private and should stay that way. Before sharing the skill beyond people entitled to the book, remove `references/thinking-in-systems/`; the guides stand on their own with short quotations.
