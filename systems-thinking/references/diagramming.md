# Diagramming a system

A diagram is one way to show a system's structure. It earns its place when it helps someone see where a problem accumulates, what moves it and who is meant to notice, or when one is asked for. Many answers are clearer as prose or a small table, and a diagram is never required.

## Notation

Four marks, the same ones used in the AI Governance Stack design-system diagram (`worked-example-ai-governance-stack.md`):

| Mark | Meaning | How to name it |
|---|---|---|
| Rectangle | **Stock:** something you could count if time stopped | A noun and a quantity: "Open actions", "Unassigned alerts" |
| Ellipse | **Flow:** a rate that fills or drains a stock | A verb or event: "New alerts", "Resolve actions" |
| Solid arrow | **Causal link:** material moving between a flow and a stock, or one step feeding the next | Usually unlabelled |
| Dashed arrow | **Feedback:** information about a stock that changes a flow | The actor and the action: "CSE assigns", "Agent follows up" |

Two additions are often useful:

- **Target stocks** are filled (pink) and annotated with the target, the owner and the review cadence. These are the stocks someone has promised to keep near a number.
- **Loop tags** `B` (balancing) or `R` (reinforcing) go on the dashed arrow that closes the loop.

The book draws the same structures with boxes, pipes with faucets, clouds, and thin curved arrows that leave their source from a small circle (Chapter 1, Figures 1 and 8). Mermaid cannot draw that circle, so the dashed arrow stands for the book's information link. A cloud is a source or sink deliberately left outside the boundary; show one only when the reader needs reminding that the chain continues.

## A Mermaid starting point

Mermaid renders in GitHub, most Markdown viewers and many chat interfaces. This shows the notation; change it freely.

```mermaid
flowchart LR
  arrive([Work arrives]) ==> backlog[Open work]
  backlog ==> finish([Complete work]) ==> done[Completed work]
  backlog ==> age([Ages past limit]) ==> stale[Open work older than limit]:::target
  stale -. "B: owner follows up" .-> finish
  note["Target: 0 older than limit<br/>Owner: team lead · weekly"]:::annotation
  stale --- note
  classDef target fill:#f8c9c9,stroke:#c0392b,color:#111;
  classDef annotation fill:none,stroke:none,color:#c0392b;
```

- `[text]` is a stock, `([text])` a flow, `==>` the pipe that carries work between them, `-. "label" .->` feedback.
- `:::target` marks a stock with a target. Attaching its annotation with `---` keeps the two together.
- `((☁))` shows a source or sink outside the boundary, and `(text)` with no border is a variable such as a goal or a rate.
- A chain of more than about four stocks gets too wide to read left to right; `flowchart TB` handles it better.

Where Mermaid will not render, the same structure reads well as a short list: the stocks, the flows, then each loop on a line as `stock → who sees it → what they do → flow it changes`.

## What makes a diagram useful

- **Begin with the stock the problem is about.** Its inflows and outflows come next, and the diagram widens only as far as the question needs.
- **Feedback arrows start at a stock and change a flow.** This follows from the book's definition of a feedback loop. If an arrow starts from a person or a meeting, the question is which stock they are looking at. If it is unclear which flow it speeds up or slows down, the loop may not be closed, and that is worth saying. Drawing the arrow to the stock a flow fills is a fair shorthand when the flow is not worth its own ellipse.
- **A stock is worth splitting when part of it is governed differently.** "Unassigned alerts" and "Unassigned alerts older than 7 days" are separate boxes in the worked example because only the second has a target and an owner. The flow between them is ageing.
- **Naming the actor on a feedback arrow shows who is expected to act.** An arrow with nobody on it is a sign that nobody is.
- **A delay is worth marking when it is long compared with how fast the stock changes.** That is where oscillation and late surprises come from.
- **Small enough to take in at a glance.** A second diagram is better than a crowded first one.
- **Show what sits outside the person's control.** A different colour or a boundary box for flows owned by other parties shows where leverage is.

## Questions to ask of a diagram

- Can each stock be counted today, and does someone know the number?
- Where does each stock fill from and drain to? An aged slice drains through its parent stock's outflow, and the last stock in a chain needs no outflow.
- Does each feedback arrow start at a stock, change a flow and name who acts?
- Does each stock with a target say what the target is and whose it is?
- Is there a stock that nobody watches? A missing loop is often the finding.

## Book diagrams to borrow from

| Structure | Where | Use it for |
|---|---|---|
| One stock, inflow and outflow | Chapter 1, Figures 1 and 5 | Any backlog or balance |
| Linked stocks in a chain | Chapter 1, Figure 4; Chapter 4, Figure 47 | Work passing between stages or parties |
| Balancing loop with a goal and a discrepancy | Chapter 1, Figures 9 and 10 | A control with a target |
| Reinforcing loop | Chapter 1, Figures 12 and 14 | Growth, compounding, erosion |
| Two balancing loops pulling on one stock | Chapter 2, Figure 15 | A fix competing with a drain |
| Reinforcing and balancing loop on one stock | Chapter 2, Figures 21 and 27 | Growth with a limit |
| Loops with perception, response and delivery delays | Chapter 2, Figures 29 and 31 | Ordering, staffing, any decision made on old data |

Each is in `thinking-in-systems/` as the original image with a Mermaid redraw beneath it. The redraws use the same notation, with plain labels for the variables the book names (goals, discrepancies, rates).
