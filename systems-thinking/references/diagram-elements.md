# Diagram elements

Six elements are enough to draw the systems this skill deals with. Each differs from the others by shape or line style, so a diagram reads the same in black and white. One accent colour is used, and only for stocks that carry a target.

A diagram is never required. Use one when it helps someone see where a problem accumulates, what moves it and who is meant to act, or when one is asked for.

![The six elements](images/diagram-elements.png)

## The elements

| Element | Drawn as | What it means | How to label it |
|---|---|---|---|
| **Stock** | Rectangle | Something that builds up and can be counted | A noun and a quantity: "Open actions" |
| **Stock with a target** | Rectangle with a heavy border and a band at the bottom | A stock someone has committed to hold at a level | The stock's name, then "◎ target 0 · weekly" in the band |
| **Flow** | Ellipse | A rate that fills or drains a stock | A verb or event: "New alerts", "Resolve actions" |
| **Decision point** | Diamond | Who or what checks a stock against its target and acts. Information goes in, work comes out | Who, and how often: "CSE triage" |
| **Pipe** | Solid arrow | Work moves along it, or is done: between stocks and flows, and out of a decision point as the action it takes | Unlabelled between stocks and flows; out of a decision point, the action: "assigns an owner" |
| **Signal** | Dotted arrow | Information: what a decision point reads, or an outside influence on a flow | What is read, when it is not obvious: "linked alerts still in fault" |

Dotted is information. Solid is work. A decision point takes information in and puts work out.

A source or sink outside the boundary is a small dashed circle. A plain label with no shape is something that feeds a signal from outside, such as customer demand.

The words are the book's. It describes flows of information as “signals that go to decision points or action points within a system”, and says of its own diagrams: “It emphasizes that action or change always proceeds through adjusting flows.” (`thinking-in-systems/01-the-basics.md` › Look Beyond the Players to the Rules of the Game; Figure 8.)

## Reading a feedback loop

A feedback loop has no symbol of its own. It is a circuit you can trace with a finger: out of a stock along a signal, into a decision point, out along a pipe as the action taken, into a flow, and back into the stock.

![Car dealership inventory](images/car-dealership-inventory.png)

In the book's car dealership the circuit is: cars on the lot → the dealer compares the lot with ten days of sales → orders to the factory → deliveries → cars on the lot. A second signal brings recent sales into the same decision point, because sales set the target. The ⏱ marks where a delay sits.

Four cases cover most loops:

- **A loop that holds a stock to a target** has a decision point. This is nearly every loop in an operating system, and it is what the book calls a balancing loop.
- **A loop that feeds itself** has no target and nobody deciding, so it has no decision point. Draw one signal from the stock back to its own flow and mark it ↻ with a few words. This is the book's reinforcing loop.
- **A physical effect** such as heat leaking from a warm room is a signal from the stock to the flow, with a few words on it. No one decides, so there is no diamond.
- **Several inputs** are several signals arriving at one decision point.

The letters B and R are not used. A reader can see the difference: a diamond means something is being held to a target, and ↻ means something is feeding itself.

## A full example

![AI Governance Stack](images/ai-governance-stack.png)

Three stocks carry targets, and each has a decision point that names who acts. A fourth decision point, the AI Agent's review, reads two stocks and acts on one flow. The CSE decision point at the bottom has two pipes out, because the CSE either resolves an action or reassigns it. The worked example in `worked-example-ai-governance-stack.md` explains it.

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
    stale -. "count" .-> lead{"Team lead<br/>weekly"}
    lead == "reassigns, escalates" ==> finish
  end
  style canvas fill:#ffffff,stroke:none
  classDef target fill:#f6d5d5,stroke:#1b1f2a,stroke-width:4px;
```

- Line 1 sets the colours and the line style. Leave it as it is.
- `subgraph canvas` and `style canvas` put a white panel behind the diagram. Draw everything between `direction` and `end`.
- Keep whichever `classDef` lines the diagram uses: `target` for a stock with a target, `outside` for a source or sink, `plain` for a loose label.

| Element | Mermaid |
|---|---|
| Stock | `[name]` |
| Stock with a target | `["name<br/><b>◎ target 0 · weekly</b>"]:::target` |
| Flow | `([name])` |
| Decision point | `{"who<br/>how often"}` |
| Pipe | `==>`, or `== "the action" ==>` out of a decision point |
| Signal | `-.->`, or `-. "what is read" .->` |
| Outside the boundary | `((☁)):::outside` |
| Plain label | `(name):::plain` |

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

Mermaid chooses its own layout. A chain of more than about four stocks gets too wide to read left to right, so use `flowchart TB` (and `direction TB`) or split it into two diagrams. For a slide, draw the same elements by hand; the images in this guide were laid out that way, and their SVG sources are in `images/`.

Where Mermaid will not render, give the same structure as a short list: the stocks and their targets, the flows, then each decision point on a line as `stock → who checks → what they do → flow it changes`.

## What makes a diagram useful

- **Begin with the stock the problem is about.** Its flows come next, and the diagram widens only as far as the question needs.
- **Put the target on the stock.** A target is a level someone wants a stock to hold, so it belongs on the stock, with how often it is checked.
- **Split a stock when part of it is governed differently.** "Unassigned alerts" and "Unassigned alerts older than 7 days" are separate boxes because only the second has a target. The flow between them is ageing.
- **A signal runs from a stock to a decision point, and the pipe leaving the decision point ends at the flow it changes.** This follows from the book's definition of a feedback loop. If a signal starts from a person or a meeting, the question is which stock they are looking at. If it is unclear which flow the decision point changes, the loop may not be closed, and that is worth saying.
- **Name who is at each decision point.** A diamond with nobody in it is a sign that nobody is.
- **Mark a delay when it is long compared with how fast the stock changes.** That is where oscillation and late surprises come from.
- **Small enough to take in at a glance.** A second diagram is better than a crowded first one.

## Questions to ask of a diagram

- Can each stock be counted today, and does someone know the number?
- Does each stock with a target say what the target is and how often it is checked?
- Does each decision point read a stock, name who acts, and change a flow?
- Is there a stock that nobody watches? A missing loop is often the finding.
- Would it still read correctly printed in black and white?

## How this relates to the book's drawings

The book draws stocks as boxes, flows as pipes with faucets, sources and sinks as clouds, and information links as thin curved arrows that leave their source from a small circle (Chapter 1, Figures 1 and 8). It writes goals and discrepancies as loose labels beside the loop and marks each loop B or R.

| In the book | Here |
|---|---|
| Box | Stock |
| Pipe with a faucet | Flow (the ellipse) on a pipe |
| Thin curved arrow from a small circle | Signal into a decision point, pipe out of it |
| Goal written as a loose label | The target band on the stock |
| Discrepancy and the decision that follows, as loose labels | Decision point |
| B in the loop | A decision point is present |
| R in the loop | A signal marked ↻ |

The book draws both halves of a loop as information links. Here the half that leaves a decision point is solid, because in an operating system it is work someone does: assigning, following up, resolving.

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

Each is in `thinking-in-systems/` as the original image with a Mermaid redraw beneath it. The redraws keep the book's own structure, with loose labels for the variables it names (goals, discrepancies, rates). When reusing one, put the target on the stock and replace the loose labels with a decision point.
