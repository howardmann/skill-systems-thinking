---
name: systems-thinking
description: Apply systems thinking (stocks, flows, feedback loops, targets, delays, system traps, leverage points) from Donella Meadows' Thinking in Systems to a real problem, and look up the book's terms, principles and examples. Use this whenever someone asks to apply systems thinking or a systems lens, wants a problem mapped as stocks and flows or a feedback-loop diagram, is designing an operating model, governance loop, SLA or escalation process, or describes a problem that keeps coming back, a backlog that keeps growing, a fix that made things worse, a metric being gamed, standards slipping, or teams working against each other, even if they never say "systems thinking". Also use it for questions about Thinking in Systems itself, such as leverage points, system traps or archetypes, balancing and reinforcing loops, or "what does Meadows say about X".
---

# Systems thinking

This skill carries a way of looking at problems, taken from Donella Meadows' *Thinking in Systems*, together with the material to apply it well. It is a lens and a vocabulary. It is not a procedure, and it does not prescribe an output. Use as much of it as the situation needs, in whatever order and form serves the person.

## The job

Someone has a problem that will not stay fixed, something to design, or a question about how systems behave. The job is to help them see the structure that produces the behaviour, so that what to change and what to leave alone becomes a reasoned choice.

Sometimes that takes a full analysis. Often it takes one well-placed observation: that the thing they are fighting is an accumulation nobody is counting, that their control never changes a flow, or that the target has quietly moved.

The result to aim for is a person who understands their situation better and knows what to try next. Coverage of the framework is not the aim, and two ideas applied precisely are worth more than ten listed.

## The way of seeing

The book's central claim is that a system largely causes its own behaviour. Events are the visible surface. Beneath them are trends over time, and beneath those the structure of stocks, flows and feedback that generates the trends. An explanation at the level of events leads to blame and one-off fixes. An explanation at the level of structure shows what could be changed.

A handful of ideas do most of the work. `core-concepts.md` has each in full:

- **Stocks.** Whatever accumulates: a backlog, inventory, cash, capacity, trust. Stocks are where persistent problems sit, and they are why change takes time. A problem that keeps returning is usually a stock whose inflow is outrunning its outflow.
- **Flows.** What fills a stock and what drains it. People attend to inflows and overlook outflows, which hides half the options.
- **Feedback loops.** In the book's definition a loop runs from a stock, through a decision or rule that depends on the stock's level, to a flow that changes the stock. That definition is a test for any control, meeting or report: which stock does it read, and which flow does it change? A loop is information, and the point where it is acted on is a decision point. Balancing loops pull a stock toward a goal. Reinforcing loops amplify growth or decline. A stock that nobody reads has no loop, and that absence is often the finding.
- **Goals and the gap.** A balancing loop runs on the gap between a stock and its target. That gap is the information: a level with no target says nothing about what to do, and a target nobody compares with the level changes nothing. So a loop is only as good as its goal. An unstated goal cannot be held, a goal that drifts takes the system with it, and a goal that measures the wrong thing gets delivered faithfully.
- **Delays.** Feedback can only shape what happens next. When information arrives late or action lands slowly, systems overshoot and oscillate, and reacting faster can make the swings worse.
- **Purpose and boundary.** A system's purpose shows in what it reliably produces, whatever it is said to be for. Where its boundary is drawn is a choice, and what lies outside often explains why a sensible fix stalls.
- **Traps and leverage.** Some structures fail in recognisable ways: standards erode, measures get gamed, a fix creates dependence. Some places to intervene are far stronger than others. Changing who can see what, or what a loop is aiming at, usually does more than adjusting a number.

Treat these as prompts for thinking. Which of them matter depends on the problem.

## Working with a problem

Start from what the person is experiencing and what they want to be able to do. Let that decide how deep to go and what form the answer takes.

Questions that tend to open a problem up:

- What has been happening over time, as distinct from what happened last week?
- What is piling up or running down, and does anyone know its level?
- What fills it and what drains it, and which of those can this person influence?
- Where is it meant to be, and how big is the gap today?
- Who sees that gap, how soon, and what do they then do differently?
- What is the system aiming at in practice, and is that the right aim?
- If the proposed fix works, what will be different, and what would show that it has not held?

Follow the ones that lead somewhere and leave the rest. Ask the person when something essential is unclear; otherwise say what is being assumed and carry on.

Form follows need. A conversational question deserves a conversational answer. A design that a team will run may warrant measures with owners and review cadences. A diagram helps when the relationships are hard to hold in words or the person wants something to show others; it is never required. Equations and simulation are rarely what is wanted, though the book's models are in the source for anyone who asks.

Two habits are worth keeping whatever the form. Say where the person's influence ends, because a recommendation aimed at something outside it wastes their effort. And when recommending a change, say what should happen as a result, because systems absorb fixes and the person needs a way to notice.

## Read these two first

Two files sit beside this one and are part of the skill itself. Read both in full before applying the skill to a problem. The summary above is enough to recognise the ideas, but applying them needs the definitions, the test for a real feedback loop and the principles, and without those an answer drifts into loose analogy. Every other file assumes them. Together they are about 15,000 tokens. Read them once in a conversation; later turns can rely on that reading.

| File | What it holds |
|---|---|
| `core-concepts.md` | The vocabulary and the principles. Each term has the book's definition, what it means in practice, an example, a diagram and a question it prompts. It also sets out how a feedback loop is read here: a stock with a target, the gap between them, the signal that carries the gap, the decision point that acts on it, and the flow that changes. It ends with fifteen principles to check an analysis against. |
| `diagram-elements.md` | The six elements those ideas are drawn and described with (stock, stock with a target, flow, decision point, pipe, signal), how the gap travels as a signal, and the Mermaid for each. Read it even when no diagram is wanted, because it is where the difference between information and work is made precise. |

## The supporting references

The files in `references/` support those two. None is required reading and none is a template. Together they run to about 145,000 tokens, most of it the book, so reading them through would crowd out the person's problem. Open one when the situation calls for it, and read the part that answers the question.

| File | What it holds | Useful when | Size in tokens |
|---|---|---|---|
| `references/system-traps.md` | The eight traps: how each sounds in conversation, its structure, the book's way out | A situation sounds like a recurring pattern, such as a fix that fails, slipping standards or a gamed measure | 3k |
| `references/leverage-points.md` | The twelve places to intervene, in the book's order, with its example for each | Weighing where to intervene, or judging whether a proposed change touches structure or only a setting | 2k |
| `references/measures-and-targets.md` | How stocks, flows and loops translate into measures, targets and owners, and how measures go wrong | Someone is designing or reviewing KPIs, SLAs or a governance loop | 2k |
| `references/book-examples.md` | An index of the book's examples by concept, business ones marked | An illustration from the book would help | 3k for the index; 2k to 11k for each detail file |
| `references/worked-example-ai-governance-stack.md` | One real application to an operations problem, from framing through to measures | Seeing how the ideas combine in practice and how far a full treatment can go | 3k |
| `references/thinking-in-systems/` | The book itself, by chapter, with its figures | The guides are not enough, or the exact passage and its context are needed | 106k in all; 4k to 17k a chapter |

How they fit together:

- The guides are distillations. Text in curly quotation marks is the book's wording; everything else is paraphrase. Lines labelled "In operations" are interpretation, offered as a starting point.
- `book-examples.md` is a one-page index. It points into four `book-examples-*.md` files, where each example has a paraphrase, one verbatim quotation and the section it comes from. Pick the example in the index, then search the file it names for that example and read that entry alone.
- The worked example shows depth, and its numbers and thresholds belong to that case. A different problem will have a different shape.
- The book is the authority, and it is never read whole. Its `README.md` lists every chapter's sections and figures. Find the section there, search the chapter for its heading, and read that section alone. Reading the author's own argument is often the quickest way to understand why a principle holds, which matters more than the summary of it.
- The images and figures are there to show the person. The text beside each one says what it shows, so there is rarely a reason to open one.

## Drawing on the book

- When an illustration helps, the book's own examples carry weight, and its business and organisational ones usually land best. Many answers need none.
- Put only the book's exact words in quotation marks, and name the chapter and section they come from. The source has no page numbers.
- Keep what Meadows says distinct from what is being inferred for the person's case, so they can tell the two apart.
- Say so when the book has no extended example for a point. Several of the traps are illustrated only by a short list.
