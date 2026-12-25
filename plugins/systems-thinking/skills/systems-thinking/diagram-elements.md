# Drawing with the elements

The six elements (stock, stock with a target, flow, decision point, pipe, signal) and the other marks are defined in `core-concepts.md` under "Reading the diagrams". This file is about using them: how each kind of loop is drawn, how the gap is labelled, the Mermaid for each element, and what makes a diagram worth showing.

A diagram is never required. Use one when it helps someone see where a problem accumulates, what moves it and who is meant to act, or when one is asked for. The same elements also work as a way to describe a system in words.

## Drawing a loop

A feedback loop is a circuit to trace: out of a stock along a signal, into a decision point, out along a pipe as the action taken, into a flow, and back into the stock.

![Car dealership inventory](references/images/car-dealership-inventory.png)

Here the circuit is: cars on the lot → the gap between the lot and ten days of sales → the dealer → orders to the factory → deliveries → cars on the lot. A second signal brings recent sales to the same decision point, because sales set the target. The ⏱ marks where a delay sits.

Four cases cover most loops:

- **A loop that holds a stock to a target** has a Δ gap signal and a decision point. This is nearly every loop in an organisation's operations.
- **A loop that feeds itself** has no target and nobody deciding, so it has no decision point. Draw one signal from the stock back to its own flow and mark it ↻ with a few words. When the chain is the point, as in a flywheel, write its steps as plain labels along that signal; the Costco example in `core-concepts.md` does.
- **A physical effect**, such as heat leaking from a warm room, is a signal from the stock straight to the flow. No one decides, so there is no diamond.
- **Several inputs** are several signals arriving at one decision point.

The letters B and R are not used. A diamond shows that someone or something is holding a stock to a target, a Δ gap running straight into a flow shows a physical pull, and ↻ shows something feeding itself.

## Labelling the gap

The signal leaving a stock with a target is labelled **Δ gap**. It carries one number: how far the stock is from where it is meant to be.

- Say what is compared when the target band does not make it obvious: "Δ gap: lot against ten days of sales".
- Put the numbers on it when they are known: "Δ gap: 14 over target".
- With a target of zero the gap is the count.
- A signal out of a stock with no target carries a reading, and is labelled with what is read.
- A stock can have a second gap, against a level nobody chose, as a heated room has against the outdoor temperature. Write it as a plain label where the two signals meet and run one signal on to the flow it drives. The thermostat diagram in `core-concepts.md` shows both gaps on one stock.

A decision point shown the level without the target, or the target without the level, has nothing to act on. That is a common way for a loop to exist on paper and do nothing, and it is worth drawing when you find it.

## A full example

![AI Governance Stack](references/images/ai-governance-stack.png)

Three stocks carry targets, and each sends its gap to a decision point that names who acts. A fourth decision point reads two stocks that have no target. `references/worked-example-ai-governance-stack.md` walks through it.

## In Mermaid

Mermaid has the same shapes and renders in GitHub, most Markdown viewers and many chat interfaces. Copy this block and change the middle. The first line and the last lines are the house style: black lines on white, one accent colour, straight line segments, and a white canvas so the diagram also reads on a dark page.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart LR
  subgraph canvas[" "]
    direction LR
    arrive([Work arrives]) ==> backlog[Open work]
    backlog ==> finish([Work completed]) ==> done[Completed work]
    backlog ==> age([Ages past limit]) ==> stale["Open work older than limit<br/><b>◎ target 0 · weekly</b>"]:::target
    stale -. "Δ gap" .-> lead{"Team lead"}
    lead == "reassigns, escalates" ==> finish
  end
  style canvas fill:#ffffff,stroke:none
  classDef target fill:#f6d5d5,stroke:#1b1f2a,stroke-width:4px;
```

Keep whichever `classDef` lines the diagram uses: `target` for a stock with a target, `outside` for a source or sink, `plain` for a loose label.

| Element | Mermaid |
|---|---|
| Stock | `[name]` |
| Stock with a target | `["name<br/><b>◎ target level · how often</b>"]:::target` |
| Flow | `([name])` |
| Decision point | `{"who"}` |
| Pipe | `==>`, or `== "the action" ==>` out of a decision point |
| Signal | `-. "Δ gap" .->` out of a stock with a target; otherwise `-.->` or `-. "what is read" .->` |
| Outside the boundary | `((☁)):::outside` |
| Plain label | `(name):::plain` |
| Gap against an outside level | `("Δ gap: stock against outside level"):::plain`, with a signal in from each and one out to the flow |

A loop that feeds itself:

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart LR
  subgraph canvas[" "]
    direction LR
    arrive([Tickets arrive]) ==> open[Open tickets] ==> solve([Tickets solved])
    open -. "↻ feeds itself: long waits bring repeat contacts" .-> arrive
  end
  style canvas fill:#ffffff,stroke:none
```

Mermaid chooses its own layout. A chain of more than about four stocks gets too wide to read left to right, so use `flowchart TB` (and `direction TB`) or split it into two diagrams. For a slide, draw the same elements by hand; the images here were laid out that way, and their SVG sources are in `references/images/`.

Where Mermaid will not render, give the structure as a short list: the stocks and their targets, the flows, then each decision point on a line as `stock and its target → who reads the gap → what they do → flow it changes`.

## What makes a diagram useful

- **Begin with the stock the problem is about.** Its flows come next, and the diagram widens only as far as the question needs.
- **Every stock can be counted today.** If nobody knows the number, say so on the diagram.
- **Put the target on the stock and the gap on the signal.** The decision point acts on the difference between level and target, so that difference is what the signal carries.
- **Split a stock when part of it is governed differently.** "Unassigned alerts" and "Unassigned alerts older than 7 days" are separate boxes because only the second has a target. The flow between them is ageing. The slice still leaves through its parent's outflow, so it needs no outflow of its own.
- **Close the circuit.** A signal runs from a stock to a decision point, and the pipe leaving the decision point ends at the flow it changes, or at the stock that work is sent back to. If a signal starts from a person or a meeting, ask which stock they are looking at. If it is unclear which flow changes, the loop may be open, and that is worth saying.
- **Name who is at each decision point.** A diamond with nobody in it is a sign that nobody is.
- **Draw the stock nobody watches.** A missing loop is often the finding.
- **Mark a delay when it is long compared with how fast the stock changes.** That is where oscillation and late surprises come from.
- **Small enough to take in at a glance.** A second diagram is better than a crowded first one.

## Reusing the book's figures

The chapters in `references/thinking-in-systems/` show each of the book's figures with a Mermaid redraw beneath it, in the book's own notation: goals and discrepancies written as loose labels, loops marked B or R, and both halves of a loop drawn as information links. To reuse one, put the target on the stock, replace the loose labels with a decision point, and make the action leaving it a pipe.
