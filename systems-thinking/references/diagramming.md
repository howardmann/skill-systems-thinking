# Diagramming a system

A reader should be able to point at the diagram and say where the problem accumulates, what moves it, and who is supposed to notice. Draw the smallest diagram that does that.

## Notation

Four marks, the same ones used in the AI Governance Stack design-system diagram (`worked-example-ai-governance-stack.md`):

| Mark | Meaning | How to name it |
|---|---|---|
| Rectangle | **Stock:** something you could count if time stopped | A noun and a quantity: "Open actions", "Unassigned alerts" |
| Ellipse | **Flow:** a rate that fills or drains a stock | A verb or event: "New alerts", "Resolve actions" |
| Solid arrow | **Causal link:** material moving between a flow and a stock, or one step feeding the next | Usually unlabelled |
| Dashed arrow | **Feedback:** information about a stock that changes a flow | The actor and the action: "CSE assigns", "Agent follows up" |

Two additions:

- **Target stocks** are filled (pink) and annotated with the target, the owner and the review cadence. These are the stocks someone has promised to keep near a number.
- **Loop tags** `B` (balancing) or `R` (reinforcing) go on the dashed arrow that closes the loop.

The book draws the same structures with boxes, pipes with faucets, clouds and thin curved arrows (Chapter 1, Figures 1 and 8). A cloud is a source or sink deliberately left outside the boundary; show one only when the reader needs reminding that the chain continues.

## Mermaid template

Mermaid renders in GitHub, most Markdown viewers and many chat interfaces. Copy this and rename the nodes.

```mermaid
flowchart LR
  arrive([Work arrives]) --> backlog[Open work]
  backlog --> finish([Complete work]) --> done[Completed work]
  backlog --> age([Ages past limit]) --> stale[Open work older than limit]:::target
  stale -. "B: owner follows up" .-> finish
  note["Target: 0 older than limit<br/>Owner: team lead · weekly"]:::annotation
  stale --- note
  classDef target fill:#f8c9c9,stroke:#c0392b,color:#111;
  classDef annotation fill:none,stroke:none,color:#c0392b;
```

- `[text]` stock, `([text])` flow, `-->` causal link, `-. "label" .->` feedback.
- `:::target` marks a stock with a target; attach its annotation with `---` so the two stay together.
- Add `((☁))` for a source or sink outside the boundary.
- Use `flowchart LR` for up to four stocks in a row. A longer chain renders too wide to read, so switch to `flowchart TB`.

When the output cannot render Mermaid (plain chat, a slide outline), give the same content as a short list: stocks, then flows, then each loop on one line as `stock → who sees it → what they do → flow it changes`.

## Drawing rules

1. **Start from the stock that hurts.** Draw the accumulation the problem is about, then its inflows and outflows, then widen only as far as the question needs.
2. **Every feedback arrow starts at a stock and changes a flow.** Draw it to the flow, or to the stock that flow fills when the flow is not worth its own ellipse. If an arrow starts from a person or a meeting, ask which stock they are looking at; if you cannot say which flow it speeds up or slows down, the loop is not closed.
3. **Split a stock when part of it is governed differently.** "Unassigned alerts" and "Unassigned alerts older than 7 days" are separate boxes because only the second has a target and an owner. The flow between them is ageing.
4. **Name the actor on every feedback arrow.** Without a named owner nobody acts on the reading.
5. **Show the delay when it matters.** Label the arrow ("monthly report", "30-day wait") when a loop acts slowly compared with how fast the stock changes; that is where oscillation and late surprises come from.
6. **Keep it to one screen.** Roughly three to six boxes (the one to three problem stocks, their aged slices and any downstream stock) and two to four loops. A second diagram is better than a crowded first one.
7. **Mark what sits outside your control.** A different colour or a boundary box for flows owned by other parties shows where leverage is.

## Check before sharing

- Can each rectangle be counted today, and does someone know the number?
- Does each stock have at least one inflow and one outflow, or a cloud? Two exceptions: an aged slice drains through its parent stock's outflow, and the last stock in a chain (completed work) needs no outflow.
- Does each dashed arrow start at a stock, change a flow, and name an actor?
- Does each target stock state a target, an owner and a cadence?
- Is there a stock that nobody watches? Say so; a missing loop is often the finding.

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

Each is in `thinking-in-systems/` as the original image with a Mermaid redraw beneath it. The redraws follow the book (`==>` for material flows, `(name)` for variables; see that folder's `README.md`). Convert to the notation above when reusing one.
