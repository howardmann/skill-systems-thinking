# Core concepts

The working vocabulary from *Thinking in Systems*, with the principle behind each term and the question it prompts. Text in curly quotes is verbatim from the glossary or "Summary of Systems Principles" in `thinking-in-systems/08-appendix.md`; cite the appendix for these quotations, because the chapter call-outs word some of them differently. *Source* lines name the chapter section in `thinking-in-systems/` where the idea is discussed; open that section before quoting from it.

## Contents

- [The building blocks](#the-building-blocks): system, stock, flow, dynamic equilibrium
- [Feedback](#feedback): feedback loop, balancing loop, goal and discrepancy, reinforcing loop, shifting dominance, delay
- [Why systems hold together](#why-systems-hold-together): resilience, self-organization, hierarchy
- [Why systems surprise us](#why-systems-surprise-us): events and structure, nonlinearity, boundaries, limiting factors, bounded rationality
- [Principles to keep in view](#principles-to-keep-in-view)

## The building blocks

### System

“A set of elements or parts that is coherently organized and interconnected in a pattern or structure that produces a characteristic set of behaviors, often classified as its “function” or “purpose.””

Three things to find: elements, interconnections, purpose. Elements are the easiest to see and usually matter least; changing the players rarely changes the game. Interconnections (rules, information, physical flows) and purpose matter most.

- Purpose is read from behaviour: “The least obvious part of the system, its function or purpose, is often the most crucial determinant of the system’s behavior.”
- *Ask:* What does this system reliably produce, whatever anyone says it is for?
- *Source:* `01-the-basics.md` › More Than the Sum of Its Parts; Look Beyond the Players to the Rules of the Game

### Stock

“An accumulation of material or information that has built up in a system over time.”

A stock is what you could count if time stopped: inventory, backlog, cash, headcount, open tickets, trust. It changes only through its flows, so it changes slowly, and it carries the past forward: “A stock is the memory of the history of changing flows within the system.”

- “Stocks act as delays or buffers or shock absorbers in systems.”
- “Stocks allow inflows and outflows to be de-coupled and independent.”
- *Ask:* What is piling up or running down? Who can state its level today?
- *Source:* `01-the-basics.md` › Bathtubs 101—Understanding System Behavior over Time

### Flow

“Material or information that enters or leaves a stock over a period of time.”

Flows are rates: arrivals, completions, hires, departures, spend. People watch inflows and forget outflows, which hides half the options: “A stock can be increased by decreasing its outflow rate as well as by increasing its inflow rate.”

- *Ask:* What fills this stock and what drains it? Which of those can we actually influence?
- *Source:* `01-the-basics.md` › Bathtubs 101

### Dynamic equilibrium

“The condition in which the state of a stock (its level or its size) is steady and unchanging, despite inflows and outflows. This is possible only when all inflows equal all outflows.”

A steady backlog is not an idle one. Work may be pouring through it. A level that holds only because inflow happens to match outflow will move as soon as either changes.

- *Source:* `08-appendix.md` › System Definitions: A Glossary

## Feedback

### Feedback loop

“A feedback loop is a closed chain of causal connections from a stock, through a set of decisions or rules or physical laws or actions that are dependent on the level of the stock, and back again through a flow to change the stock.”

This definition works as a test for any control, review or governance step. A closed loop will:

1. look at a **stock** (which one?),
2. run through a **decision or rule** (whose, comparing against what?),
3. change a **flow** (which one, by how much?).

If any of the three is missing, the loop is open and the stock is unmanaged.

- Feedback cannot fix the past: “The information delivered by a feedback loop—even nonphysical feedback—can affect only future behavior; it can’t deliver a signal fast enough to correct behavior that drove the current feedback.”
- *Ask:* When this number moves, who sees it, how soon, and what do they then do differently?
- *Source:* `01-the-basics.md` › How the System Runs Itself—Feedback; `02-a-brief-visit-to-the-systems-zoo.md` › A Stock with Two Competing Balancing Loops—a Thermostat (feedback affects only future behaviour)

### Balancing loop (B)

“Balancing feedback loops are equilibrating or goal-seeking structures in systems and are both sources of stability and sources of resistance to change.”

A balancing loop pulls a stock toward a goal: a thermostat, a reorder point, an SLA, a budget. It works on the gap between the goal and the actual level.

- The goal has to allow for everything else acting on the stock: “A stock-maintaining balancing feedback loop must have its goal set appropriately to compensate for draining or inflowing processes that affect that stock. Otherwise, the feedback process will fall short of or exceed the target for the stock.” In the thermostat example the room settles below the setting because heat keeps leaking while the furnace catches up.
- A balancing loop also resists change you want. If a stock will not move, look for the loop holding it in place.
- *Ask:* What is the target, who set it, and is the corrective flow strong enough for the drain it is fighting?
- *Source:* `01-the-basics.md` › Stabilizing Loops—Balancing Feedback; `02-a-brief-visit-to-the-systems-zoo.md` › A Stock with Two Competing Balancing Loops—a Thermostat

### Goal, target and discrepancy

Every balancing loop holds a desired level. The difference between desired and actual is the discrepancy, and the size of the discrepancy drives the response. Three things follow: an unstated goal cannot be managed, a goal that drifts drags the system with it (see Drift to Low Performance in `system-traps.md`), and a goal that measures the wrong thing will be met faithfully (see Seeking the Wrong Goal).

### Reinforcing loop (R)

“Reinforcing feedback loops are self-enhancing, leading to exponential growth or to runaway collapses over time.”

More leads to more: interest on savings, capital that produces output that is reinvested, reputation that brings customers who build reputation. The same structure runs downhill: lost customers reduce revenue, which reduces service, which loses customers.

- Nothing physical grows forever: “In physical, exponentially growing systems, there must be at least one reinforcing loop driving the growth *and* at least one balancing loop constraining the growth, because no system can grow forever in a finite environment.”
- *Ask:* What feeds on its own success here, and what will eventually limit it?
- *Source:* `01-the-basics.md` › Runaway Loops—Reinforcing Feedback; `02-a-brief-visit-to-the-systems-zoo.md` › A Renewable Stock Constrained by a Nonrenewable Stock—an Oil Economy (limits to growth)

### Shifting dominance

“Complex behaviors of systems often arise as the relative strengths of feedback loops shift, causing first one loop and then another to dominate behavior.”

Growth that levels off, or a stable system that suddenly runs away, is usually one loop losing strength to another. Ask which loop is in charge now and what would hand control to a different one.

- *Source:* `02-a-brief-visit-to-the-systems-zoo.md` › A Stock with One Reinforcing Loop and One Balancing Loop—Population and Industrial Economy

### Delay

“A delay in a balancing feedback loop makes a system likely to oscillate.”

Delays sit in perceiving a change, deciding to respond, and the response taking effect. The car dealership in Chapter 2 has all three, and its inventory swings as a result. Reacting faster made the swings worse; reacting more gently damped them.

- “Changing the length of a delay may make a large change in the behavior of a system.”
- “When there are long delays in feedback loops, some sort of foresight is essential.”
- *Ask:* How old is the information by the time someone acts on it, and how long before the action shows up in the stock?
- *Source:* `02-a-brief-visit-to-the-systems-zoo.md` › A System with Delays—Business Inventory; `04-why-systems-surprise-us.md` › Ubiquitous Delays

## Why systems hold together

### Resilience

“The ability of a system to recover from perturbation; the ability to restore or repair or bounce back after a change due to an outside force.”

Resilience comes from many loops that can restore the system in different ways, and it is usually invisible until it is gone. Tuning for efficiency or stability often spends it. “Systems need to be managed not only for productivity or stability, they also need to be managed for resilience.”

- *Source:* `03-why-systems-work-so-well.md` › Resilience

### Self-organization

“The ability of a system to structure itself, to create new structure, to learn, or diversify.”

The capacity of people and teams to invent new ways of working. Rules that demand uniformity suppress it.

- *Source:* `03-why-systems-work-so-well.md` › Self-Organization

### Hierarchy and suboptimization

Subsystems nested in larger systems reduce the information any one part must handle. The failure mode is suboptimization: “The behavior resulting from a subsystem’s goals dominating at the expense of the total system’s goals.” The reverse failure is too much central control. “Hierarchical systems evolve from the bottom up. The purpose of the upper layers of the hierarchy is to serve the purposes of the lower layers.”

- *Source:* `03-why-systems-work-so-well.md` › Hierarchy; Interlude: Why the Universe Is Organized into Hierarchies—a Fable

## Why systems surprise us

### Events, behaviour, structure

“System structure is the source of system behavior. System behavior reveals itself as a series of events over time.”

Three levels of explanation. Events are what happened this week. Behaviour is the trend over months. Structure is the stocks, flows and loops that produce the trend. Explanations at the event level invite blame and one-off fixes; explanations at the structure level show what to change.

- *Source:* `04-why-systems-surprise-us.md` › Beguiling Events

### Nonlinearity

“Many relationships in systems are nonlinear.”

Twice the push does not give twice the result, and a little more load can tip a system from fine to failing. Be wary of extrapolating from the range you have seen.

- *Source:* `04-why-systems-surprise-us.md` › Linear Minds in a Nonlinear World; Interlude: Spruce Budworms, Firs, and Pesticides

### Boundaries

“There are no separate systems. The world is a continuum. Where to draw a boundary around a system depends on the purpose of the discussion.”

The clouds in a diagram mark where you chose to stop looking. Draw the boundary around what the question needs, say what is outside it, and redraw it when the problem keeps coming from outside.

- *Source:* `04-why-systems-surprise-us.md` › Nonexistent Boundaries

### Limiting factor

“At any given time, the input that is most important to a system is the one that is most limiting.”

Adding more of what is already plentiful does nothing. Growth itself changes which input is scarce, so the limit moves: “Any physical entity with multiple inputs and outputs is surrounded by layers of limits.”

- *Ask:* What is the one input that, if increased, would raise output now? What will be the next limit after that?
- *Source:* `04-why-systems-surprise-us.md` › Layers of Limits

### Bounded rationality

“The logic that leads to decisions or actions that make sense within one part of a system but are not reasonable within a broader context or when seen as a part of the wider system.”

People act sensibly on the information, incentives and pressures in front of them. Replacing the person leaves the behaviour unchanged if the position is unchanged. Change what the position can see and is rewarded for.

- “The bounded rationality of each actor in a system may not lead to decisions that further the welfare of the system as a whole.”
- *Source:* `04-why-systems-surprise-us.md` › Bounded Rationality

## Principles to keep in view

Short enough to check an analysis against:

1. Behaviour comes from structure. Look for the stocks, flows and loops before looking for someone to blame.
2. Find the stock first. Problems that persist are almost always accumulations.
3. A stock can be moved through either its inflow or its outflow. Check both.
4. A control is only real if it reads a stock, compares it with a goal and changes a flow.
5. Feedback informs the next decision, never the one already made. Shorten a delay that is long compared with how fast the stock moves, or build in foresight; where the stock already oscillates, respond more gently, not faster.
6. Every balancing loop needs an explicit goal that accounts for the other drains on the stock.
7. Every growth loop meets a limit. Ask which one, and when.
8. The purpose a system serves shows in what it does. Measure that.
9. Boundaries are a choice. State yours and what lies outside it.
10. People respond to the information and incentives of their position. Redesign the position.
