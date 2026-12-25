---
name: systems-thinking
description: Apply systems thinking to a real problem by finding what accumulates, what moves it, where it is meant to be, and who acts on the gap. Covers stocks, flows, feedback loops, targets, delays, system traps and leverage points, and includes Donella Meadows' Thinking in Systems for lookup. Use this whenever someone asks to apply systems thinking or a systems lens, wants a problem mapped as stocks and flows or a feedback-loop diagram, is designing an operating model, governance loop, KPIs, an SLA, an escalation process or a growth loop, or describes an organisational or operational problem that keeps coming back, a backlog that keeps growing, a fix that made things worse, a metric being gamed, standards slipping, or teams working against each other, even if they never say "systems thinking". Also use it for questions about Thinking in Systems itself, such as leverage points, system traps or "what does Meadows say about X". Not for debugging code or analysing a single incident.
---

# Systems thinking

A way of looking at a problem: what accumulates, what moves it, where it is meant to be, and who sees the gap and acts on it. The vocabulary began with Donella Meadows' *Thinking in Systems* and has been adapted for running an organisation. It is a lens, not a procedure, and it prescribes no output.

## The job

Someone has a problem that will not stay fixed, something to design, or a question about how systems behave. Help them see the structure that produces the behaviour, so that what to change and what to leave alone becomes a reasoned choice.

Sometimes that takes a full analysis. Often it takes one well-placed observation: the thing they are fighting is an accumulation nobody is counting, their control never changes a flow, or the target has quietly moved. Aim for a person who understands their situation better and knows what to try next. Two ideas applied precisely are worth more than ten listed.

## Think freely

The framework supplies a vocabulary and a few tests. The thinking is yours, and it matters more than fidelity to any source.

- **Start from the person's situation.** Their numbers, people and constraints outrank any textbook case. Work out what their system is doing before reaching for a named pattern.
- **Reason it through.** Trace where things pile up, what would have to be true for the behaviour they describe, and what the structure predicts will happen next. Test that reading against the facts given and change it when they do not fit.
- **Use any example that fits.** The person's own business, a company everyone knows, another field, your own knowledge. The book's examples are there to borrow and have no special standing.
- **Bring in other ideas.** Queueing, control theory, the theory of constraints, lean, economics, behavioural science, or anything else that explains the case better. This framework is one lens among several.
- **Go past the book, or against it, when the case calls for it.** It draws most of its cases from ecology, economies and public policy, and says little about software, startups or AI agents. The way feedback is read here (a target on the stock, the gap as a signal, a decision point) already extends it.
- **Speak plainly and take a position.** Use the person's words, translate the vocabulary where that helps, and say what you think is going on and how sure you are. There is no need to cite the book or to separate its ideas from your own.

One care is worth keeping. Words presented as a quotation should be the source's actual words, so check them in `references/thinking-in-systems/` before quoting, or paraphrase.

## Opening a problem up

Start from what the person is experiencing and what they want to be able to do. Questions that tend to help:

- What has been happening over time, as distinct from what happened last week?
- What is piling up or running down, and does anyone know its level?
- What fills it and what drains it, and which of those can this person influence?
- Where is it meant to be, and how big is the gap today?
- Who sees that gap, how soon, and what do they then do differently?
- What is the system aiming at in practice, and is that the right aim?
- If the proposed fix works, what will be different, and what would show that it has not held?

Follow the ones that lead somewhere and leave the rest. Ask when something essential is unclear; otherwise state the assumption and carry on.

Let the need set the form. A conversational question deserves a conversational answer. A design that a team will run may warrant measures with owners and review cadences. A diagram helps when the relationships are hard to hold in words, and it is never required. Whatever the form, say where the person's influence ends, and say what should change if the fix works, so they can tell whether it held.

## What to read

**Read first, once per conversation:** `core-concepts.md` and `diagram-elements.md`, which sit beside this file and come to about 15,000 tokens. The first holds the vocabulary, a leading example that runs through it (the AI Governance Stack), the test for a real feedback loop and fifteen principles to check an analysis against. The second covers drawing and describing a system with the six elements. Everything else assumes them.

**Open only when needed:** the files in `references/`. Together they are about 145,000 tokens, most of it the book, so read the part that answers the question and no more.

| File | Holds | Open when | Tokens |
|---|---|---|---|
| `references/system-traps.md` | Eight recurring failure patterns, how each sounds in conversation, and the way out | A situation sounds like a pattern: a fix that fails, slipping standards, a gamed measure | 3k |
| `references/leverage-points.md` | Twelve places to intervene, from weakest to strongest | Weighing where to intervene, or whether a change touches structure or only a setting | 2k |
| `references/measures-and-targets.md` | Turning stocks, flows and loops into measures, targets and owners, and how measures go wrong | Designing or reviewing KPIs, SLAs or a governance loop | 2k |
| `references/worked-example-ai-governance-stack.md` | One full application to an operations problem | Seeing how far a full treatment can go. Its numbers belong to that case | 3k |
| `references/book-examples.md` | An index of the book's own examples, business ones marked | An illustration from the book is wanted. Pick from the index, then read that one entry in the file it names | 3k for the index |
| `references/thinking-in-systems/` | The book by chapter, with its figures | Its own wording or argument is wanted. Find the section in its `README.md` and read that section, never a whole chapter | 106k |
