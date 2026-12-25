---
name: systems-thinking
description: Apply systems thinking (stocks, flows, feedback loops, targets, delays, system traps, leverage points) from Donella Meadows' Thinking in Systems to a real problem, and look up the book's terms, principles and examples. Use this whenever someone asks to apply systems thinking or a systems lens, wants a problem mapped as stocks and flows or a feedback-loop diagram, is designing an operating model, governance loop, SLA or escalation process, or describes a problem that keeps coming back, a backlog that keeps growing, a fix that made things worse, a metric being gamed, standards slipping, or teams working against each other, even if they never say "systems thinking". Also use it for questions about Thinking in Systems itself, such as leverage points, system traps or archetypes, balancing and reinforcing loops, or "what does Meadows say about X".
---

# Systems thinking

A practical way to analyse a problem as a system and design changes that hold, drawn from Donella Meadows' *Thinking in Systems*. The book's full text is bundled as source material; the guides in `references/` distil it for use.

The central idea: a system's behaviour comes from its structure. Problems that persist are usually accumulations (stocks) whose inflows and outflows are governed by feedback loops that are missing, too slow, aimed at the wrong goal, or fighting each other.

## Pick the mode

- **Apply:** the person has a problem, process or design to work on. Follow the method below.
- **Look up:** the person asks what the book says, wants a definition, a principle or an example. Answer from the references, quote the book exactly, and say where it comes from. See "Using the book".
- **Diagram:** the person wants a system drawn. Follow `references/diagramming.md`; steps 2 to 4 of the method supply the content.

Questions often mix modes. When a look-up question carries a live problem ("what does Meadows call this, and what should we do?"), answer the look-up from the book first, then add a short, clearly labelled application: the one or two actions that follow, and how the person will know they worked. That is a light pass through steps 6 and 7, not the full method.

## The method

Work through these in order. Do not skip steps 1 to 3: the later steps need a named stock and its flows.

### 1. Frame the problem as behaviour over time

State what has been happening as a trend, not an incident: what is rising, falling, oscillating or stuck, and over what period. Then say what the system appears to be for, judged by what it actually produces. Set the boundary: what is inside the scope the person can change, and what sits outside it and can stall the chain.

Why: events invite blame and one-off fixes. A trend points at structure, and a stated boundary shows where the person's influence ends.

When the thing being designed does not exist yet, there is no trend to describe. State instead the behaviour the design should produce and the failure it must avoid, and carry on from step 2.

### 2. Find the stocks

Name what accumulates: the thing the person wants less of (backlog, risk, debt, defects) or more of (capacity, cash, trust, skilled people). A stock is something you could count if time stopped. If part of a stock is treated differently once it ages or crosses a threshold, split it out.

Why: a persistent problem is an accumulation, and the stock is also the source of delay. Until the stock is named and countable nobody is managing it.

### 3. Trace the flows

For each stock list what fills it and what drains it, who or what sets each rate, and which rates are within the person's influence. Check the outflow as carefully as the inflow; a stock can be brought down by draining faster as well as by filling slower.

### 4. Map the feedback loops

For each stock ask: when its level changes, who notices, how soon, what do they compare it with, and which flow do they change?

- A loop that pulls the stock toward a target is **balancing (B)**. Record the target, the owner, the cadence and the action.
- A loop where more leads to more, or less to less, is **reinforcing (R)**. Record what feeds it and what will limit it.
- A stock nobody watches has **no loop**. That absence is often the main finding.

Apply the book's definition as a test: a real feedback loop reads a stock, passes through a decision or rule, and changes a flow. A meeting, report or dashboard that changes no flow is not a control. Note the delays in each loop, since feedback can only shape future behaviour and slow loops overshoot.

### 5. Set measures and targets

Turn the structure into numbers: the level and age profile of each stock, the rate of each flow, and for each balancing loop the target, owner, cadence and action. Put one outcome measure, tied to the system's purpose, above the loop measures so activity cannot pass for results. `references/measures-and-targets.md` covers how to choose thresholds, what to do before there is a baseline, and what changes when software or an AI agent runs a loop.

### 6. Diagnose and choose where to intervene

Compare the pattern with the system traps in `references/system-traps.md` and name only the ones that fit the evidence. For a new design, read the traps as the ways it could fail or be gamed, and build the guard in. Then pick one to three interventions, favouring structure over parameter tweaks: make a stock visible to the people who can act on it, add a missing loop, change a delay, change a rule or incentive, correct the goal. For a short answer, checking these five is enough, starting with visibility, which is usually the cheapest. Before shortening a delay in a system that already oscillates, check the direction: the book's car dealer made the swings worse by reacting faster. `references/leverage-points.md` ranks all twelve options and gives the book's example for each.

### 7. Say how it will be tested

State what should change and by when: which measure moves first, which follows, and what the stock's trend should look like over the next few review cycles. Pose two or three what-if questions against the design (the inflow doubles; the owner is away; the target is met by gaming it). Recommend a small proving run and a date to come back and check the gain has held.

Why: stated expectations show whether the design worked, and gains decay when attention moves on.

## Keep it proportionate

Use steps 1 to 5 every time, and end with at least one intervention and how it will be tested. Name a trap, or bring in resilience, hierarchy or paradigms, only when the evidence calls for it, and then only the one or two that matter.

- Aim for one to three problem stocks, two to four loops, at most three traps and three interventions. A loop that checks an automated reviewer or audits a measure counts toward the four.
- Stay qualitative. Describe expected behaviour over time in words. Build equations or simulations only if asked; the book's models are in the source appendix if they are wanted.
- If the stock or the boundary is unclear, ask one or two questions. Otherwise state assumptions and proceed.
- Match the size of the answer to the request. A quick question gets a few paragraphs.
- When asked for one page, use three parts: the system in brief (purpose, stock, boundary), one table that merges loops and measures (measure, target, who reads it and how often, action when off target), and two or three lines on what to watch for and how it will be tested.
- Include a Mermaid diagram when one was asked for or the answer is a document. In a short conversational answer, give each loop on one line (stock → who sees it → what they do → flow it changes) and offer the diagram.

## Output for a full analysis

Use these sections, dropping any that add nothing:

1. **The system in brief:** the trend, the purpose it serves in practice, the boundary.
2. **Diagram:** Mermaid, in the notation in `references/diagramming.md`.
3. **Stocks, flows and loops:** a table: stock; inflows; outflows; loop (B or R), owner, target, cadence. Note a delay where it is long compared with how fast the stock moves.
4. **Measures and targets:** outcome measure first, then one row per target stock.
5. **Traps to watch:** only those that fit, each with the evidence and the way out.
6. **Where to intervene:** each change tied to a stock, flow or loop.
7. **How we will know:** expected behaviour over time, what-if checks, the proving run.

## References

| Read | When |
|---|---|
| `references/core-concepts.md` | Defining a term, or checking an analysis against the principles |
| `references/diagramming.md` | Drawing any system diagram |
| `references/measures-and-targets.md` | Step 5, or reviewing someone's KPIs and SLAs |
| `references/system-traps.md` | Step 6, or when a pattern sounds familiar (fixes that fail, gaming, drift, escalation) |
| `references/leverage-points.md` | Step 6, or when asked where to intervene |
| `references/book-examples.md` | Finding the book's example for a concept. A one-page index, business examples marked, into the four `book-examples-*.md` files, which give a paraphrase, a verbatim quotation and the source location for each |
| `references/worked-example-ai-governance-stack.md` | Seeing the method applied to an operations problem; a model for depth. For section order use "Output for a full analysis" above |
| `references/thinking-in-systems/` | The full book text by chapter, with figures. Start from its `README.md`. Read a chapter when the guides are not enough or an exact passage is needed |

## Using the book

- Illustrate with the book's own examples, found through `references/book-examples.md` or in the chapter files. Prefer the business and organisational ones (marked ● in the index); its "Examples to reach for first" list names the most useful.
- Quote exactly. Copy wording from the source files and name the chapter and section; the source has no page numbers. Put only verbatim text in quotation marks and paraphrase everything else. Set a passage that contains quotation marks of its own as a blockquote.
- In an applied answer, one well-chosen example or quotation from the book is plenty, and none is fine when the person has not asked about the book. Say plainly when the book has no extended example for a point; several traps are illustrated only by a list.
- Keep the book's claims and your application of them distinct, so the person can tell what Meadows said from what is being inferred for their case.
