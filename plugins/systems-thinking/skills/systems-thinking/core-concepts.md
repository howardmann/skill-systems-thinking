# Core concepts

The working vocabulary from *Thinking in Systems*. Each term has the book's definition, what it means in practice, an example from the book, and a diagram where the structure is easier to see than to describe. Text in curly quotes is verbatim from the glossary or "Summary of Systems Principles" in `references/thinking-in-systems/08-appendix.md`; cite the appendix for these quotations, because the chapter call-outs word some of them differently. The exceptions are the two under Goal, target and the gap, which come from `01-the-basics.md` › Stabilizing Loops—Balancing Feedback. *Source* lines name the chapter section in `references/thinking-in-systems/` where the idea is discussed; open that section before quoting from it. Examples are paraphrased from the book, except the leading example, the AI Governance Stack, and one under Reinforcing loop that is marked as coming from outside it. Where the book draws the concept, its own figure is shown, followed by the same system drawn with this skill's six elements, which are set out under "Reading the diagrams" below. The diagrams under Hierarchy, Events, Limiting factor and Bounded rationality are plain sketches of an idea, not stock-and-flow diagrams.

## Contents

- [Reading the diagrams](#reading-the-diagrams): the six elements and what each means
- [The leading example: the AI Governance Stack](#the-leading-example-the-ai-governance-stack): one system introduced whole, which each section below returns to
- [The building blocks](#the-building-blocks): system, stock, flow, dynamic equilibrium
- [Feedback](#feedback): feedback loop, balancing loop, goal, target and the gap, reinforcing loop, shifting dominance, delay
- [Why systems hold together](#why-systems-hold-together): resilience, self-organization, hierarchy
- [Why systems surprise us](#why-systems-surprise-us): events and structure, nonlinearity, boundaries, limiting factors, bounded rationality
- [Principles to keep in view](#principles-to-keep-in-view)

## Reading the diagrams

Every stock-and-flow diagram in this guide is drawn with the same six elements.

![The six elements](references/images/diagram-elements.png)

| Element | Drawn as | What it means | How to label it |
|---|---|---|---|
| **Stock** | Rectangle | Something that builds up and can be counted | A noun and a quantity: "Open actions" |
| **Stock with a target** | Rectangle with a heavy border and a band at the bottom | A stock someone has committed to hold at a level. Level and target together give the gap | The stock's name, then the target and how often it is read in the band: "◎ target 0 · weekly" |
| **Flow** | Ellipse | A rate that fills or drains a stock | A verb or event: "New alerts", "Resolve actions" |
| **Decision point** | Diamond | Who or what reads the gap between a stock and its target, and acts on it. Information goes in, work comes out | Who acts: "Team lead". Add how often when the target band does not say |
| **Pipe** | Solid arrow | Work moves along it, or is done: between stocks and flows, and out of a decision point as the action it takes | Unlabelled between stocks and flows; out of a decision point, the action: "assigns an owner" |
| **Signal** | Dotted arrow | Information that is read. Out of a stock with a target it is the gap (Δ): how far the level is from the target. Otherwise it is a reading, or an outside influence on a flow | "Δ gap" out of a stock with a target. Otherwise what is read: "tickets reopened this week" |

Dotted is information. Solid is work. A decision point takes information in and puts work out, and the information it acts on is the gap between a stock and its target.

Other marks:

- A small dashed circle is a source or sink outside the boundary of the diagram.
- A plain label with no shape is something outside the system that influences a flow, such as customer demand. It is also used for a step along a signal: a gap against an outside level, where the two signals being compared meet, or a link in a chain that feeds itself.
- Δ gap marks a discrepancy: usually between a stock and its target, which is what a decision point acts on, and sometimes between a stock and an outside level, as with a room and the weather.
- ↻ on a signal marks a loop that feeds itself, and ⏱ marks a delay.

A feedback loop has no symbol of its own. It is the circuit you can trace: out of a stock along a signal that carries the gap to its target, into a decision point, out along a pipe as the action taken, into a flow, and back into the stock. The book marks its loops B for balancing and R for reinforcing. Here a balancing loop is a Δ gap signal that runs into a decision point, where someone holds a stock to a target, or straight into a flow, where a physical effect does the pulling. A reinforcing loop is a signal marked ↻.

`diagram-elements.md` has the Mermaid for each element and how to draw each kind of loop.

## The leading example: the AI Governance Stack

One system runs through this guide: the AI Governance Stack, an operating model for getting priority building faults resolved. Faults were being detected faster than they were being resolved, so unresolved risk piled up, and the old model of monthly meetings and ad hoc escalation had no loop strong enough to pull it back. The stack was designed as a system: name the stocks, put a target on the part of each that has waited too long, and give every target someone who sees the gap and acts.

![AI Governance Stack](references/images/ai-governance-stack.png)

Read it in three passes:

- **The work runs along the top.** New alerts arrive and wait as unassigned alerts. Giving one an owner turns it into an open action, and resolving it moves it to resolved actions. These are the stocks and flows.
- **The shaded boxes are where the system is held to account.** Each is the part of a stock that has waited too long: alerts unassigned for more than 7 days, actions with no update for 30 days, and actions handed to the customer success (CS) team for more than 2 days. Each carries a target of zero and says how often it is read. P1-2 on the diagram means priority 1 and 2 faults.
- **The diamonds are who acts.** Each reads the gap from its shaded box along a dotted signal and does work along a solid pipe: a customer success engineer (CSE) assigns an owner, the AI Agent follows up, the CSE resolves or reassigns. A fourth diamond, the AI Agent's review, reads open and resolved actions and reassigns the ones that need help to the CS team.

Above the loops sits one outcome: 80% of priority actions completed each month.

Each section below opens by returning to this system and looking at one part of it more closely. `references/worked-example-ai-governance-stack.md` has the full treatment, with its boundary, its measures and the four levels that run it.

## The building blocks

### In the governance stack: the building blocks

- **The system.** Its elements are alerts, actions, site teams, contractors, CSEs and the AI Agent. Its interconnections are assignment, follow-up, review and escalation. Its purpose is priority faults resolved, measured as 80% completed each month. Its designers described it as a new system, not another workflow.
- **The stocks.** Unassigned alerts, open actions and resolved actions. The first two together are the unresolved risk the system exists to shrink.
- **The flows.** New alerts fill the first stock. Assigning an owner moves an alert into open actions, and resolving it moves it out. Ageing moves items into the shaded boxes.
- **Inflow and outflow.** The inflow is faults occurring in buildings, which whoever runs the stack cannot turn down. So the design works on the outflow: it speeds resolution and makes the stock visible at every level.
- **Equilibrium.** Before the stack, detection ran ahead of resolution, so the stock rose. It stops rising only when the outflow matches the inflow.

### System

“A set of elements or parts that is coherently organized and interconnected in a pattern or structure that produces a characteristic set of behaviors, often classified as its “function” or “purpose.””

Three things to find: elements, interconnections, purpose. Elements are the easiest to see and usually matter least. Interconnections (rules, information, physical flows) and purpose matter most.

**Example: a football team.** The book changes one thing at a time to show what carries the system:

| Change | What happens |
|---|---|
| Every player (the elements) | Still recognisably a football team |
| The rules (the interconnections) | A different game |
| The purpose, from winning to losing | The system changes profoundly with every player and rule the same |

The same holds for organisations: the book notes that General Motors and the U.S. Congress stay themselves as their members change.

- Purpose is read from behaviour: “The least obvious part of the system, its function or purpose, is often the most crucial determinant of the system’s behavior.” A government that proclaims environmental protection and funds little of it does not have that purpose.
- *Ask:* What does this system reliably produce, whatever anyone says it is for?
- *Source:* `01-the-basics.md` › More Than the Sum of Its Parts; Look Beyond the Players to the Rules of the Game

### Stock

“An accumulation of material or information that has built up in a system over time.”

A stock is what you could count if time stopped: inventory, backlog, cash, headcount, open tickets, trust. It changes only through its flows, so it changes slowly, and it carries the past forward: “A stock is the memory of the history of changing flows within the system.”

**Example: inventories in a supply chain.** Stock held by distributors, wholesalers and retailers lets factories run steadily while demand jumps about, and lets customers be served while production varies. Each inventory absorbs the mismatch between what arrives and what leaves.

![Book, Figure 1](references/thinking-in-systems/figures/fig-01.png)

*Book, Figure 1: how to read a stock-and-flow diagram. Boxes are stocks, pipes with faucets are flows, clouds are sources and sinks left out of the picture.*

The supply chain in the same notation:

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart LR
  subgraph canvas[" "]
    direction LR
    src((☁)):::outside ==> make([production]) ==> dist[distributor inventory] ==> ship([shipments]) ==> shop[retail inventory] ==> sales([sales]) ==> sink((☁)):::outside
  end
  style canvas fill:#ffffff,stroke:none
  classDef outside stroke-dasharray:3 3;
```

- “Stocks act as delays or buffers or shock absorbers in systems.”
- “Stocks allow inflows and outflows to be de-coupled and independent.”
- *Ask:* What is piling up or running down? Who can state its level today?
- *Source:* `01-the-basics.md` › Bathtubs 101—Understanding System Behavior over Time

### Flow

“Material or information that enters or leaves a stock over a period of time.”

Flows are rates: arrivals, completions, hires, departures, spend. People watch inflows and forget outflows, which hides half the options: “A stock can be increased by decreasing its outflow rate as well as by increasing its inflow rate.”

**Example: building a workforce.** A company can grow its headcount by hiring more, or by losing fewer people to quitting and firing. Both raise the stock, and the book points out that the two strategies can have very different costs.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart LR
  subgraph canvas[" "]
    direction LR
    src((☁)):::outside ==> hire([hiring]) ==> staff[workforce] ==> leave([quitting and firing]) ==> sink((☁)):::outside
  end
  style canvas fill:#ffffff,stroke:none
  classDef outside stroke-dasharray:3 3;
```

A stock can have several of each. The book's reservoir:

![Book, Figure 3](references/thinking-in-systems/figures/fig-03.png)

*Book, Figure 3: a reservoir with two inflows and two outflows.*

- *Ask:* What fills this stock and what drains it? Which of those can we actually influence?
- *Source:* `01-the-basics.md` › Bathtubs 101

### Dynamic equilibrium

“The condition in which the state of a stock (its level or its size) is steady and unchanging, despite inflows and outflows. This is possible only when all inflows equal all outflows.”

A steady backlog is not an idle one. Work may be pouring through it. A level that holds only because inflow happens to match outflow will move as soon as either changes.

**Example: the bathtub.** A tub holds 50 gallons and drains at 5 gallons a minute. After 5 minutes the tap is opened at 5 gallons a minute.

| Minutes | Inflow | Outflow | Water in the tub |
|---|---|---|---|
| 0 to 5 | 0 | 5 a minute | Falls from 50 to 25 |
| 5 onward | 5 a minute | 5 a minute | Holds at 25 |

The level stops at whatever it had reached when the two flows became equal. Nothing about the tub is at rest.

![Book, Figure 7](references/thinking-in-systems/figures/fig-07.png)

*Book, Figure 7: the flows (top) and the water in the tub (bottom).*

- *Source:* `01-the-basics.md` › Bathtubs 101, Figures 5 to 7; `08-appendix.md` › System Definitions: A Glossary

## Feedback

### In the governance stack: feedback

Apply the test for a closed loop, set out under Feedback loop below, to the first shaded box:

1. **Stock:** priority alerts unassigned and in fault for more than 7 days.
2. **Target and gap:** the target is zero, so the gap is the count.
3. **Decision point:** CSE triage, every week.
4. **Flow:** assigning an owner, which is the New actions flow that drains unassigned alerts.

All four are present, so the loop is closed. The stack has three loops of this kind:

| Stock with a target | Target, and how often it is read | Decision point | What it does, and the flow that changes |
|---|---|---|---|
| Priority alerts unassigned for more than 7 days | 0, weekly | CSE triage | Assigns an owner: New actions |
| Priority actions with no update for 30 days | 0, monthly | AI Agent and CSE | Follows up: Resolve actions |
| Actions with the CS team for more than 2 days | 0, weekly | CSE | Resolves the action, or reassigns it back to open actions |

- **Target and gap.** Every target is zero, so each gap is a number anyone can read off the queue.
- **A decision point with no target.** The AI Agent's review holds nothing to a level. It reads resolved actions whose linked alerts are still in fault, and open or resolved actions that need support, and sends them to the CS team. It catches what the three loops would miss, such as an action closed while the fault is still there.
- **Delay.** The weekly and monthly cadences are the loops' delays, and the 7, 30 and 2 day limits decide when an item counts as late. The AI Agent's review shortens the time between something going wrong and someone seeing it.
- **Balancing and reinforcing.** Every loop in the diagram is balancing: each holds a stock to a target. None feeds itself.

### Feedback loop

“A feedback loop is a closed chain of causal connections from a stock, through a set of decisions or rules or physical laws or actions that are dependent on the level of the stock, and back again through a flow to change the stock.”

This definition works as a test for any control, review or governance step. A closed loop will:

1. look at a **stock** (which one?),
2. compare it with a **target**, which gives a **gap** (what target, and how big is the gap today?),
3. run through a **decision or rule** that acts on the gap (whose?),
4. change a **flow** (which one, by how much?).

If any of the four is missing, the loop is open and the stock is unmanaged. The second is the one most often missing: a number is reported, but nothing says what it should be, so nobody can tell whether to act. (A loop that feeds itself has no target and no gap; see Reinforcing loop.)

**Example: a checking account.** As the cash in the account falls, you decide to work more hours, which raises the money coming in. When the balance is comfortable you ease off. You could act on spending instead. Either way the gap between the balance and what feels comfortable, read by you, changes one of the stock's own flows.

![Book, Figure 8](references/thinking-in-systems/figures/fig-08.png)

*Book, Figure 8: how the book draws feedback. The thin curved arrow is an information link: it leaves the stock from a small circle and points at the flow it adjusts.*

The checking account, drawn with this skill's elements:

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart LR
  subgraph canvas[" "]
    direction LR
    src((☁)):::outside ==> earn([earnings]) ==> cash["cash in account<br/><b>◎ target: a comfortable balance</b>"]:::target ==> spend([spending]) ==> sink((☁)):::outside
    cash -. "Δ gap: balance against a comfortable balance" .-> you{"You<br/>each statement"}
    you == "work more or fewer hours" ==> earn
  end
  style canvas fill:#ffffff,stroke:none
  classDef target fill:#f6d5d5,stroke:#1b1f2a,stroke-width:4px;
  classDef outside stroke-dasharray:3 3;
```

- Feedback cannot fix the past: “The information delivered by a feedback loop—even nonphysical feedback—can affect only future behavior; it can’t deliver a signal fast enough to correct behavior that drove the current feedback.”
- *Ask:* When this number moves, who sees it, how soon, and what do they then do differently?
- *Source:* `01-the-basics.md` › How the System Runs Itself—Feedback; `02-a-brief-visit-to-the-systems-zoo.md` › A Stock with Two Competing Balancing Loops—a Thermostat (feedback affects only future behaviour)

### Balancing loop (B)

“Balancing feedback loops are equilibrating or goal-seeking structures in systems and are both sources of stability and sources of resistance to change.”

A balancing loop pulls a stock toward a goal: a thermostat, a reorder point, an SLA, a budget. It runs on the gap between the goal and the actual level. The gap is the information the loop carries, and the correction is sized by it.

**Example: the thermostat.** The furnace loop pulls the room toward the setting. A second balancing loop, heat leaking outside, pulls it toward the outdoor temperature. With the thermostat set at 18°C the room levels off slightly below 18°C, because the leak keeps draining heat while the furnace is still responding.

![Book, Figure 15](references/thinking-in-systems/figures/fig-15.png)

*Book, Figure 15: room temperature regulated by a thermostat and furnace. Each B marks a balancing loop.*

With this skill's elements. The room has two gaps. The gap against the setting goes to the thermostat, which acts on it. The gap against the outside temperature drives the leak directly, with nobody deciding:

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart LR
  subgraph canvas[" "]
    direction LR
    s((☁)):::outside ==> furnace([heat from furnace]) ==> room["room temperature<br/><b>◎ target: thermostat setting</b>"]:::target ==> leak([heat to outside]) ==> k((☁)):::outside
    room -. "Δ gap: room against setting" .-> t{"Thermostat"}
    t == "furnace on or off" ==> furnace
    room -.-> gapout("Δ gap: room against outside"):::plain
    outside(outside temperature):::plain -.-> gapout
    gapout -. "bigger gap, faster leak" .-> leak
  end
  style canvas fill:#ffffff,stroke:none
  classDef target fill:#f6d5d5,stroke:#1b1f2a,stroke-width:4px;
  classDef outside stroke-dasharray:3 3;
  classDef plain fill:none,stroke:none;
```

- The goal has to allow for everything else acting on the stock: “A stock-maintaining balancing feedback loop must have its goal set appropriately to compensate for draining or inflowing processes that affect that stock. Otherwise, the feedback process will fall short of or exceed the target for the stock.”
- A balancing loop also resists change you want. If a stock will not move, look for the loop holding it in place.
- *Ask:* What is the target, who set it, and is the corrective flow strong enough for the drain it is fighting?
- *Source:* `01-the-basics.md` › Stabilizing Loops—Balancing Feedback; `02-a-brief-visit-to-the-systems-zoo.md` › A Stock with Two Competing Balancing Loops—a Thermostat, Figure 15

### Goal, target and the gap

Every balancing loop holds a desired level. The book calls it the goal; this skill calls it the target and draws it on the stock. The difference between desired and actual is the gap, which the book calls the discrepancy: “It is the gap, the discrepancy, between your actual and desired levels of energy for work that drives your decisions to adjust your daily caffeine intake.”

The gap is the information a balancing loop runs on. In the diagrams it is the signal labelled Δ gap, running from the stock with a target to the decision point. Three things follow:

- **A level without a target is not a signal.** "42 open tickets" says nothing about what to do until it is set against where the stock is meant to be.
- **A target nobody compares with the level changes nothing.** Someone or something has to see the gap, at a decision point, often enough to act on it.
- **The response follows the size of the gap.** A large gap brings a strong correction, and the correction eases as the gap closes: “The change is faster at first, and then slower, as the discrepancy between the stock and the goal decreases.”

The goal itself deserves the same scrutiny. An unstated goal cannot be managed, a goal that drifts drags the system with it (see Drift to Low Performance in `references/system-traps.md`), and a goal that measures the wrong thing will be met faithfully (see Seeking the Wrong Goal).

**Examples: the thermostat lesson in business.** The book draws the same lesson three times: a goal that ignores what drains the stock in the meantime will be missed.

| Goal | What drains the stock while you act | Result if the goal ignores it |
|---|---|---|
| Restock a store to its target inventory | Goods keep selling while the order is on its way | Inventory is never quite high enough |
| Grow the workforce to a new headcount | People keep leaving during the hiring | Headcount falls short |
| Pay off a credit card | New charges and interest accrue while you pay | The debt does not come down as planned |

The book's first balancing loop shows the goal and the gap as named parts of the loop:

![Book, Figure 9](references/thinking-in-systems/figures/fig-09.png)

*Book, Figure 9: the energy level of a coffee drinker. The desired level and the actual level meet in the discrepancy, which drives the correction.*

With this skill's elements, the target sits on the stock and the gap travels on the signal:

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart LR
  subgraph canvas[" "]
    direction LR
    stored[stored energy in body] ==> mob([metabolic mobilization of energy]) ==> avail["energy available for work<br/><b>◎ target: desired energy level</b>"]:::target ==> spend([energy expenditure]) ==> k((☁)):::outside
    avail -. "Δ gap: actual against desired energy" .-> you{"The coffee drinker"}
    you == "drinks coffee" ==> mob
  end
  style canvas fill:#ffffff,stroke:none
  classDef target fill:#f6d5d5,stroke:#1b1f2a,stroke-width:4px;
  classDef outside stroke-dasharray:3 3;
```

- *Ask:* What is the target, how big is the gap today, and who sees that number?
- *Source:* `01-the-basics.md` › Stabilizing Loops—Balancing Feedback, Figure 9; `02-a-brief-visit-to-the-systems-zoo.md` › A Stock with Two Competing Balancing Loops—a Thermostat

### Reinforcing loop (R)

“Reinforcing feedback loops are self-enhancing, leading to exponential growth or to runaway collapses over time.”

More leads to more: interest on savings, capital that produces output that is reinvested, reputation that brings customers who build reputation. The same structure runs downhill: lost customers reduce revenue, which reduces service, which loses customers.

**Example: reinvestment in capital.** The more machines and factories there are, the more output they produce, and the more output there is, the more can be invested in new machines and factories. The book calls this the central engine of growth in an economy.

![Book, Figure 14](references/thinking-in-systems/figures/fig-14.png)

*Book, Figure 14: reinvestment in capital. R marks the reinforcing loop.*

With this skill's elements:

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart LR
  subgraph canvas[" "]
    direction LR
    s((☁)):::outside ==> inv([investment]) ==> capital[capital]
    capital -. "↻ feeds itself: more capital, more output to reinvest" .-> inv
    frac(fraction of output invested):::plain -.-> inv
  end
  style canvas fill:#ffffff,stroke:none
  classDef outside stroke-dasharray:3 3;
  classDef plain fill:none,stroke:none;
```

A reinforcing loop grows by a percentage, so it doubles on a schedule. The book's shortcut: doubling time is about 70 divided by the growth rate in percent. $100 at 7% doubles in 10 years; at 5% it takes 14.

**Example from outside the book: Costco.** A reinforcing loop working in a company's favour, taken from two articles on Costco's annual report (linked below). The stock that feeds itself is paying members:

1. Members buy in volume from a deliberately small range of around 4,000 products.
2. That volume gives Costco pricing power with its suppliers, so its costs fall.
3. Markups are capped at never more than 14%, so a lower cost becomes a lower price and does not stay as margin.
4. Lower prices bring in more members and keep the ones it has. Renewal runs at around 90%.
5. More members buy more volume, and the loop goes round again.

In the diagram the steps are written along the signal, so the loop can be traced from the stock back to its own inflow.

Cash from sales and from the annual fee of roughly $65 pays for new warehouses, more than 900 so far. Each one adds members and volume, which is the same loop one turn further out.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart LR
  subgraph canvas[" "]
    direction LR
    s((☁)):::outside ==> join([members join]) ==> members[paying members] ==> lapse([members lapse]) ==> k((☁)):::outside
    members -.-> vol(more volume):::plain -.-> power(more buying power, lower costs):::plain -.-> price(lower prices):::plain -. "↻ feeds itself" .-> join
    cap(markup cap: never more than 14%):::plain -.-> price
  end
  style canvas fill:#ffffff,stroke:none
  classDef outside stroke-dasharray:3 3;
  classDef plain fill:none,stroke:none;
```

What makes it worth studying is how deliberately the loop is kept closed:

- **A rule closes it.** The markup cap is what sends each supplier saving back to members. Without the cap the saving would stop at the margin and the chain would end at step 3. It plays the part that the fraction of output invested plays in the book's capital loop: it sets how strongly the stock feeds its own inflow.
- **The fee pays for the rule.** Membership fees are over 50% of total profits, which is what lets the margin on goods stay thin.
- **The drains are kept small.** The fee selects for members who spend more and steal less: stock lost to theft and damage is around 0.1% of sales against an industry average of 1.6%. Staff are paid 37% more than Walmart's and about 90% stay. Costco pays more for sites so that a rival cannot open next door.

Neither article says what will limit this loop. The book's rule is that something will, so the question to keep asking is which balancing loop arrives first.

*Source, outside the book:* "How Costco makes money" (https://mannhowie.com/how-costo-makes-money) and "How Costco avoids failure? Focus on what sucks" (https://mannhowie.com/how-to-avoid-failure). Figures are as the first article gives them where the two differ; the second gives the markup cap as 15% and the fee as US$60.

- Nothing physical grows forever: “In physical, exponentially growing systems, there must be at least one reinforcing loop driving the growth *and* at least one balancing loop constraining the growth, because no system can grow forever in a finite environment.”
- *Ask:* What feeds on its own success here, and what will eventually limit it?
- *Source:* `01-the-basics.md` › Runaway Loops—Reinforcing Feedback, Figures 12 to 14; `02-a-brief-visit-to-the-systems-zoo.md` › A Renewable Stock Constrained by a Nonrenewable Stock—an Oil Economy (limits to growth)

### Shifting dominance

“Complex behaviors of systems often arise as the relative strengths of feedback loops shift, causing first one loop and then another to dominate behavior.”

Growth that levels off, or a stable system that suddenly runs away, is usually one loop losing strength to another. Ask which loop is in charge now and what would hand control to a different one.

**Example: capital stock.** Investment of output is a reinforcing loop; depreciation is a balancing loop on the same stock. Capital grows while investment outruns depreciation, holds steady when they match, and declines when wear-out wins. Which loop dominates depends on the share of output reinvested and how long the capital lasts.

![Book, Figure 27](references/thinking-in-systems/figures/fig-27.png)

*Book, Figure 27: a reinforcing loop of investment and a balancing loop of depreciation on one stock.*

With this skill's elements:

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart LR
  subgraph canvas[" "]
    direction LR
    s((☁)):::outside ==> inv([investment]) ==> capital[capital stock] ==> dep([depreciation]) ==> k((☁)):::outside
    capital -. "↻ feeds itself: more capital, more output to reinvest" .-> inv
    frac(investment fraction):::plain -.-> inv
    capital -. "the more capital, the more wears out" .-> dep
    life(capital lifetime):::plain -.-> dep
  end
  style canvas fill:#ffffff,stroke:none
  classDef outside stroke-dasharray:3 3;
  classDef plain fill:none,stroke:none;
```

The thermostat shows the same shift over a day: on a very cold night the leak overwhelms the furnace and the room cools with the heating full on; as the outside warms the furnace loop takes over again.

- *Source:* `02-a-brief-visit-to-the-systems-zoo.md` › A Stock with One Reinforcing Loop and One Balancing Loop—Population and Industrial Economy, Figure 27

### Delay

“A delay in a balancing feedback loop makes a system likely to oscillate.”

Delays sit in perceiving a change, deciding to respond, and the response taking effect.

**Example: the car dealership.** A dealer keeps enough cars on the lot to cover ten days of sales and orders from the factory to close any gap. Her loop has three delays: she averages recent sales before trusting a change, she corrects only part of a shortfall with each order, and the factory takes days to deliver.

![Book, Figure 31](references/thinking-in-systems/figures/fig-31.png)

*Book, Figure 31: the dealership with its perception, response and delivery delays.*

With this skill's elements:

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart LR
  subgraph canvas[" "]
    direction LR
    s((☁)):::outside ==> deliveries([deliveries]) ==> lot["inventory of cars on the lot<br/><b>◎ target: ten days of sales</b>"]:::target ==> sales([sales]) ==> k((☁)):::outside
    demand(customer demand):::plain -.-> sales
    lot -. "Δ gap: lot against ten days of sales" .-> dealer{"The dealer"}
    sales -. "recent sales ⏱ averaged" .-> dealer
    dealer == "orders to factory ⏱ delivery" ==> deliveries
  end
  style canvas fill:#ffffff,stroke:none
  classDef target fill:#f6d5d5,stroke:#1b1f2a,stroke-width:4px;
  classDef outside stroke-dasharray:3 3;
  classDef plain fill:none,stroke:none;
```

When sales rise by 10 percent and stay there:

| What she does | What the inventory does |
|---|---|
| Orders on the delayed information she has | Drops, overshoots when the larger orders land, then swings back and forth |
| Reacts faster by trusting sales changes sooner | Much the same, if anything slightly worse |
| Reacts faster by correcting shortfalls more quickly | Swings get much worse |
| Reacts more gently, spreading the correction out | Swings damp and the lot settles at its new level |

![Book, Figure 32](references/thinking-in-systems/figures/fig-32.png)

*Book, Figure 32: inventory after a 10 percent rise in sales, with the delays in place.*

The oscillation comes from the structure, not from her judgement, and the delay she cannot change (the factory's) matters most. The book's comment on the third row is that she found a strong lever and pulled it the wrong way.

- “Changing the length of a delay may make a large change in the behavior of a system.”
- “When there are long delays in feedback loops, some sort of foresight is essential.”
- *Ask:* How old is the information by the time someone acts on it, and how long before the action shows up in the stock?
- *Source:* `02-a-brief-visit-to-the-systems-zoo.md` › A System with Delays—Business Inventory, Figures 29 to 36; `04-why-systems-surprise-us.md` › Ubiquitous Delays

## Why systems hold together

### In the governance stack: what holds it together

- **Hierarchy.** Four levels each run a loop at their own pace. The detection platform works in real time, the AI Agent reviews on a schedule, CSEs triage and escalate daily and weekly, and a manager reports and governs monthly. Site teams and contractors own the resolution itself.
- **Resilience.** The AI Agent's review exists to catch failures of the other loops. The rollout also includes a step called Stabilise: return to a portfolio after its first push and check that the gains have held, because a loop left unattended drifts.

### Resilience

“The ability of a system to recover from perturbation; the ability to restore or repair or bounce back after a change due to an outside force.”

Resilience comes from many loops that can restore the system in different ways, and it is usually invisible until it is gone. Tuning for efficiency or stability often spends it. “Systems need to be managed not only for productivity or stability, they also need to be managed for resilience.”

**Example: just-in-time deliveries.** Delivering products to retailers and parts to manufacturers just in time has reduced inventory instability and cut costs in many industries. It has also left production more exposed to disruptions in fuel supply, traffic, computer systems and labour, because the buffer stock that used to absorb them is gone. The book's other business example is the large organisation whose feedback has to travel through so many layers that it arrives late and distorted.

- *Ask:* What has been removed in the name of efficiency that used to absorb shocks?
- *Source:* `03-why-systems-work-so-well.md` › Resilience

### Self-organization

“The ability of a system to structure itself, to create new structure, to learn, or diversify.”

The capacity of people and teams to invent new ways of working. It needs freedom, experiment and some disorder, which is why it is often traded away for short-term productivity and control.

**Example: from coal and steam to the assembly plant.** The book's picture of a society self-organizing is a handful of ideas elaborated over time into assembly plants, cities and a worldwide communications network. Its picture of the opposite is the organisation that treats workers as mechanical parts of a production process, and economic policy that favours established enterprises over upstarts.

The book's image for complex structure growing from a simple rule is the Koch snowflake: add a smaller triangle to the middle of every side, and repeat.

![Book, Figure 46](references/thinking-in-systems/figures/fig-46.png)

*Book, Figure 46: a Koch snowflake.*

- *Ask:* Where can people here change how the work is done, and what stops them?
- *Source:* `03-why-systems-work-so-well.md` › Self-Organization, Figure 46

### Hierarchy and suboptimization

Subsystems nested in larger systems reduce the information any one part must handle. The failure mode is suboptimization: “The behavior resulting from a subsystem’s goals dominating at the expense of the total system’s goals.” The reverse failure is too much central control. “Hierarchical systems evolve from the bottom up. The purpose of the upper layers of the hierarchy is to serve the purposes of the lower layers.”

**Example: the two watchmakers.** Hora and Tempus both made watches of about a thousand parts. Tempus assembled each watch in one piece, and it fell apart whenever he was interrupted. Hora built stable subassemblies of about ten elements, combined ten of those into larger assemblies and ten of those into a watch, so an interruption cost him only the piece in hand. Hora prospered. Stable intermediate forms are what let complex systems be built and survive.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart TB
  subgraph canvas[" "]
    direction TB
    whole[Whole system: the company] --> a[Subsystem: division]
    whole --> b[Subsystem: division]
    a --> a1[Team]
    a --> a2[Team]
    b --> b1[Team]
    b --> b2[Team]
  end
  style canvas fill:#ffffff,stroke:none
```

Suboptimization in the book is the team member who cares more for personal glory than for the team winning, and the corporation that bribes a government for its own advantage. Overcontrol is the coach who interferes with a good player's on-the-spot judgement.

- *Ask:* Is a part doing well at the expense of the whole, or is the centre stopping the parts from doing their job?
- *Source:* `03-why-systems-work-so-well.md` › Hierarchy; Interlude: Why the Universe Is Organized into Hierarchies—a Fable

## Why systems surprise us

### In the governance stack: where it can surprise

- **Events and structure.** A stuck ticket is an event. The structure behind it was an ageing stock that nobody was assigned to read. The fix was structural: targets and decision points, in place of chasing individual tickets.
- **Boundaries.** Inside the boundary are visibility of unresolved risk, alert quality, assurance, escalation and governance. Outside it are contractor schedules, purchase approvals, parts lead times and a facility manager's willingness to engage. The stack cannot resolve a fault. It can make sure someone owns it.
- **Limiting factors.** At the old volume the limit was manual review of every priority item, by six engineers overseeing 340 sites. The AI Agent removes that limit by handling volume and leaving judgement to people. The next limit is likely to sit outside the boundary.
- **Bounded rationality.** Each person acts on what they can see. An assignee can close an action while the fault is still present, so the review reads the alert data and reopens it. Making the unresolved stock visible at every level changes what each person is able to act on.

### Events, behaviour, structure

“System structure is the source of system behavior. System behavior reveals itself as a series of events over time.”

Three levels of explanation. Explanations at the event level invite blame and one-off fixes; explanations at the structure level show what to change.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart TB
  subgraph canvas[" "]
    direction TB
    e["Events: what happened today"] --> b["Behaviour: the pattern over months or years"]
    b --> s["Structure: the stocks, flows and loops that produce the pattern"]
  end
  style canvas fill:#ffffff,stroke:none
```

**Example: a company losing market share.** The event-level explanation is whatever a competitor just did. The book's reading is that competitors are there to pick up the advantage but rarely cause the loss; the company produces it, at least in part, through its own policies. Its other example is the nightly news explaining each day's stock-market move by another event (the dollar, an election), which gives no ability to change anything.

- *Ask:* Is this explanation about an event, a trend, or the structure behind the trend?
- *Source:* `00-introduction.md`; `04-why-systems-surprise-us.md` › Beguiling Events

### Nonlinearity

“Many relationships in systems are nonlinear.”

Twice the push does not give twice the result, and a little more load can tip a system from fine to failing. Be wary of extrapolating from the range you have seen.

**Example: traffic on a highway.** Over a wide range, adding cars barely changes speed. Past that range, a few more cars make speed fall quickly, and at some density traffic stops.

| Cars on the road | Speed |
|---|---|
| Light to moderate | Barely changes |
| Heavy | Falls quickly with each addition |
| Beyond a threshold | Zero: a jam |

The book's business example is advertising: a little awakens interest in a product, a lot causes disgust.

- *Ask:* Where is the threshold, and how close to it is the system running?
- *Source:* `04-why-systems-surprise-us.md` › Linear Minds in a Nonlinear World; Interlude: Spruce Budworms, Firs, and Pesticides

### Boundaries

“There are no separate systems. The world is a continuum. Where to draw a boundary around a system depends on the purpose of the discussion.”

The clouds in a diagram mark where you chose to stop looking. Draw the boundary around what the question needs, say what is outside it, and redraw it when the problem keeps coming from outside.

**Example: behind the car dealer's clouds.** In the dealership diagram cars arrive from a cloud and leave into one. Behind the first cloud are raw materials, processing and production; behind the second are the stocks consumers hold and eventually discard.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart LR
  subgraph canvas[" "]
    direction LR
    c1((☁)):::outside ==> del([deliveries]) ==> lot[inventory of cars on the lot] ==> sales([sales]) ==> c2((☁)):::outside
  end
  style canvas fill:#ffffff,stroke:none
  classDef outside stroke-dasharray:3 3;
```

![Book, Figure 47](references/thinking-in-systems/figures/fig-47.png)

*Book, Figure 47: some of the stocks behind the clouds.*

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart LR
  subgraph canvas[" "]
    direction LR
    s((☁)):::outside ==> proc([raw materials processing]) ==> raw[raw materials] ==> prod([production]) ==> inv[inventory] ==> sales([sales]) ==> home[consumers' home stocks] ==> discard([depreciation or discard]) ==> k((☁)):::outside
  end
  style canvas fill:#ffffff,stroke:none
  classDef outside stroke-dasharray:3 3;
```

Whether the wider chain matters depends on the question. The book warns against both errors: a boundary too narrow (highways built to relieve traffic that attract housing along their length) and one too wide (diagrams that connect everything to everything).

- *Ask:* What have I left behind a cloud, and does the answer change if I look there?
- *Source:* `04-why-systems-surprise-us.md` › Nonexistent Boundaries, Figures 47 to 49

### Limiting factor

“At any given time, the input that is most important to a system is the one that is most limiting.”

Adding more of what is already plentiful does nothing. Growth itself changes which input is scarce, so the limit moves: “Any physical entity with multiple inputs and outputs is surrounded by layers of limits.”

**Example: a fast-growing company.** In Jay Forrester's corporate-growth model the limit moves each time the company removes one:

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart TB
  subgraph canvas[" "]
    direction TB
    l1["Sales win orders faster than the factory can fill them: delivery delays lose customers"] --> f1([Expand production capacity])
    f1 --> l2["Hiring in a hurry, training too little: poor quality loses customers"]
    l2 --> f2([Invest in worker training])
    f2 --> l3["Quality improves, orders pour in: order fulfilment and record keeping clog"]
  end
  style canvas fill:#ffffff,stroke:none
```

“And so forth,” the book says. Its conclusion is that there will always be limits, and that managers who do not choose and enforce their own will have them imposed.

- *Ask:* What is the one input that, if increased, would raise output now? What will be the next limit after that?
- *Source:* `04-why-systems-surprise-us.md` › Layers of Limits

### Bounded rationality

“The logic that leads to decisions or actions that make sense within one part of a system but are not reasonable within a broader context or when seen as a part of the wider system.”

People act sensibly on the information, incentives and pressures in front of them. Replacing the person leaves the behaviour unchanged if the position is unchanged. Change what the position can see and is rewarded for.

**Example: the critic in the manager's seat.** Move someone into a position they used to criticise and they meet its information flows, incentives and pressures, and will most likely behave as their predecessors did. Business people over- and under-invest for the same reason: none of them knows what the others plan or what customers will buy.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart LR
  subgraph canvas[" "]
    direction LR
    pos["What the position can see, is rewarded for and is pressed by"] --> dec([Decisions that are sensible from there]) --> res[Result for the whole system]
    res -. "often invisible from the position" .-> pos
  end
  style canvas fill:#ffffff,stroke:none
```

The book's remedy is to change the position's information. In a Dutch suburb of near-identical houses, families whose electricity meter was in the front hall used less than those whose meter was in the basement.

- “The bounded rationality of each actor in a system may not lead to decisions that further the welfare of the system as a whole.”
- *Ask:* What can this person see and what are they rewarded for? Would I act differently in their seat?
- *Source:* `04-why-systems-surprise-us.md` › Bounded Rationality; Interlude: Electric Meters in Dutch Houses

## Principles to keep in view

Short enough to check an analysis against. Principles 4 to 9 are how this skill reads a loop that holds a stock to a target: the book's goal, discrepancy and information flow, under the names used in the diagrams.

**Structure**

1. Behaviour comes from structure. Look for the stocks, flows and loops before looking for someone to blame.
2. Find the stock first. Problems that persist are almost always accumulations.
3. A stock changes only through its flows. It can be moved through its inflow or its outflow, so check both.

**Feedback**

4. A stock that matters carries a target. The desired level belongs on the stock, with how often it is checked.
5. The gap is the signal. A balancing loop runs on the difference between a stock's level and its target. A level with no target says nothing about what to do, and a target nobody compares with the level changes nothing.
6. A loop is an information flow. The gap has to reach someone who can act, soon enough to matter. Ask who sees it, how old it is when they do, and whether it arrives as a gap or as a bare number.
7. Every loop that holds a stock to a target has a decision point: a named person, an agent or a rule that reads the gap and acts. Information goes in and work comes out. A target with nobody at its decision point is unowned. A loop that feeds itself, or a physical effect, has none.
8. Action lands on a flow, and the rate of that flow follows the gap. A large gap calls for a strong correction, and the correction eases as the gap closes, so the last stretch is the slowest. If the response is the same whatever the size of the gap, the gap is not steering it.
9. A control is real only when four things are present: a stock, a gap against its target, a decision point that sees the gap, and a flow that changes. Find the one that is missing.
10. Set the target with the drains in mind. A balancing loop falls short of a goal that ignores what drains the stock while the correction is on its way.
11. Feedback informs the next decision, never the one already made. Shorten a delay that is long compared with how fast the stock moves, or build in foresight; where the stock already oscillates, respond more gently, not faster.
12. Every growth loop meets a limit. Find what sets its strength, such as the share of each gain that is fed back in, then ask which limit arrives first, and when.

**The whole system**

13. The purpose a system serves shows in what it does. Measure that.
14. Boundaries are a choice. State yours and what lies outside it.
15. People respond to the information and incentives of their position. Redesign the position.
