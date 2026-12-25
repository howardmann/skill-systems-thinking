# Worked example: the AI Governance Stack

CIM's AI Governance Stack is the house example of this method applied to an operations problem: priority building faults (P1-2) were being detected faster than they were being resolved. The facts and figures below come from the "AI Governance Stack" deck (Google Slides); the section "Why this is systems thinking" is this skill's reading of it against the book.

Use it as the model for depth and shape when applying the method elsewhere. It is not a template to copy node for node.

## 1. The problem, stated as behaviour over time

- Detection is not the gap. PEAK surfaces faults, priorities and action updates across portfolios.
- Resolution is not keeping pace with detection. Each month across direct accounts: 16k alerts faulted across 340 sites, 6k+ actions updated across 540 assignees, overseen by 6 Customer Success Engineers (CSEs).
- The old operating model (monthly meetings, individual habits, ad hoc escalation, no SLAs, manual review of every P1-2 item) was built for lower volume and does not scale.

Stated this way the problem is a stock that keeps growing because its inflow outruns its outflow, with no loop strong enough to pull it back.

## 2. Boundary: what is inside the operating system

| Inside CIM's operating system (accountable) | Outside CIM's direct control (where the chain can stall) |
|---|---|
| Visibility of unresolved P1-2 operational risk | Contractor schedules and DDM time allocated |
| Alert and rule quality, tuning and feedback | Purchase approvals and maintenance budget |
| Responding to support queries and feedback | Unclear mechanical vs BMS accountability |
| AI assurance review across P1-P3 | Parts availability and lead times |
| Escalation of stuck or unassigned items | FM willingness to engage with CIM |
| Governance cadence and portfolio reporting | Champions unable to unblock site teams |

Site operators and contractors own resolution. CIM owns the operating system around it: detection, assurance, escalation, governance.

## 3. The stock and its flows

![Stock and flow framing from the deck](images/ai-governance-stack-stock-and-flow.png)

| | |
|---|---|
| **Stock** | Unresolved operational risk: unassigned P1-2 alerts in fault, the overdue P1-2 action follow-up queue, reopened P1-2 overdue actions |
| **Inflow** | New and ageing P1-2 fault alerts; overdue open P1-2 actions; P1-2 actions reopened after AI Agent Hannah's review |
| **Outflow** | Resolved P1-2 actions, driven by site teams and contractors and accelerated by the stack |

> The job of the system is to shrink the stock by speeding the outflow, while making stock visible at every level.

## 4. The system diagram

Original (Excalidraw, deck appendix "AI Governance Centre: Design System"):

![Design system diagram from the deck](images/ai-governance-stack-design-system.png)

The same structure in Mermaid, using the notation in `diagramming.md`:

```mermaid
flowchart LR
  na([New alerts]) --> ua[Unassigned alerts]
  ua --> nact([New actions]) --> oa[Open actions]
  oa --> ra([Resolve actions]) --> res[Resolved actions]

  ua --> a7(["Aging P1-2 alerts > 7d"]) --> s7["Unassigned P1-2 alerts > 7d"]:::target
  s7 -. "B1: CSE assigns" .-> nact

  oa --> a30(["Aging stale P1-2 actions > 30d"]) --> s30["Open P1-2 actions > 30d,<br/>no update > 30d"]:::target
  s30 -. "B2: Hannah follows up" .-> oa
  oa -. "Hannah resolves" .-> res

  ua -. "Hannah QA" .-> fq([Flag QA])
  oa -. "Hannah QA" .-> fq
  res -. "Hannah QA" .-> fq
  fq --> qa[QA actions]:::target
  qa -. "B3: CSE resolves" .-> res

  t7["Weekly target 0<br/>CSE owns"]:::annotation --- s7
  t30["Monthly target 0<br/>CSE + Hannah own"]:::annotation --- s30
  tqa["Monthly target 0 assigned to CIM<br/>CSE + Hannah own"]:::annotation --- qa

  classDef target fill:#f8c9c9,stroke:#c0392b,color:#111;
  classDef annotation fill:none,stroke:none,color:#c0392b;
```

What to notice in the drawing:

- The main chain along the top is ordinary work: alerts become actions, actions get resolved.
- Each pink box is a slice of a stock that has aged past a limit. Splitting it out is what lets it carry a target and an owner.
- Every dashed arrow names who acts and ends where their action changes the flow of work.

## 5. The feedback loops

![Two balancing loops from the deck](images/ai-governance-stack-two-loops.png)

| Loop | Stock it watches | Target | Owner and cadence | What the owner does |
|---|---|---|---|---|
| **B1 Assignment** | Unassigned P1-2 alerts in continuous fault for more than 7 days | Zero | CSE, weekly triage | Assigns an owner or escalates the ownership gap |
| **B2 Action updates** | Open P1-2 actions more than 30 days old with no update in 30 days, plus actions reopened by Hannah | Zero awaiting follow-up | AI Agent Hannah follows up; CSE reviews every Hannah P1-2 comment | Comments on overdue actions, reopens premature closures |
| **B3 QA** | QA flags: false positives and reopened actions assigned to CIM | Zero, monthly | CSE and Hannah | Resolves the flag |

Assigning alerts and following up actions are leading indicators. The outcome measure sits above both loops: **80% monthly P1-2 completion**.

## 6. Who runs which loop: the four levels

![Lifecycle from the deck](images/ai-governance-stack-lifecycle.png)

| Level | Owner | Cadence | Job | AI or human |
|---|---|---|---|---|
| 1 Detect | PEAK platform (FDD rules engine) | 24/7 real time | Detect faults, prioritise, notify site teams of P1-2 issues | AI |
| Site-owned: Approve | Site FM | As work arrives | Review, assign owner, approve work | Human |
| Site-owned: Action | Contractor and Site FM | As work arrives | Update, fix or close | Human |
| 2 Assure | PEAK AI Agent Hannah (P1-5) | Scheduled review | Review alerts and actions, flag false alerts, reopen actions not fixed, follow up overdue actions | AI |
| 3 Escalate | CIM CS Engineer | Daily / weekly | Review Hannah's escalations, triage P1-2 unassigned for 7 days, support site-team escalations | Human + AI |
| 4 Govern | CIM CS Manager | Monthly | Report portfolio performance, escalate backlogs, recognise top performers, drive action | Human + AI |

AI handles volume. Humans handle judgement. Governance keeps priority issues moving.

## 7. Measures

| Kind | Measure | Target |
|---|---|---|
| Outcome | P1-2 monthly completion rate | 80% |
| Target stock | P1-2 alerts unassigned in fault for more than 7 days | 0, weekly |
| Target stock | P1-2 actions older than 30 days with no update in 30 days, plus reopened | 0, monthly |
| Target stock | QA actions assigned to CIM | 0, monthly |
| Context (flows) | Alerts faulted per month, actions updated per month, reviewers available | Tracked, not targeted |

## 8. How it was tested, and how it is kept from decaying

- **Proof run.** The QIC portfolio blitz showed that a focused operating rhythm reduces gaps and improves resolution performance.
- **Stabilise before scaling.** The rollout sequence is: QIC blitz → next portfolio blitz → *Stabilise: revisit QIC, hold gains* → major AU portfolios → major direct accounts → partner playbook → extend to P3-5. The deck's reason: "When attention moves to the next portfolio, gains can decay. The Stabilise step revisits QIC and proves performance holds before we go wider."
- **Reporting loop.** Regular "the good, the bad and the ugly" reporting to senior stakeholders and operations teams.

## Why this is systems thinking

This section is the skill's reading of the design against *Thinking in Systems*.

| Design choice | Principle from the book | Where |
|---|---|---|
| "We designed a new system, not another workflow": name the stock of unresolved risk and count it | A stock is the memory of the history of changing flows; you cannot manage what accumulates without seeing it | Ch. 1, Bathtubs 101 |
| Shrink the stock by speeding the outflow, since inflow (faults occurring) is not CIM's to turn down | A stock can be changed through its outflow as well as its inflow | Ch. 1, Bathtubs 101 |
| Each loop watches one stock, compares it with a target, and acts on a flow | A feedback loop runs from a stock, through decisions that depend on its level, back through a flow | Ch. 1, How the System Runs Itself |
| Explicit targets of zero aged items and 80% completion | A balancing loop needs a goal, set to compensate for the other drains on the stock | Ch. 2, thermostat |
| Weekly and monthly cadences instead of ad hoc escalation; AI review so information arrives while it is still useful | Delays in balancing loops cause overshoot and late correction; information can only affect future behaviour | Ch. 2, car dealership; Ch. 4, Ubiquitous Delays |
| Making unresolved P1-2 risk visible at every level | Leverage point 6: information flows, who does and does not have access to information | Ch. 6 |
| SLAs and named owners per layer | Leverage point 5: rules; leverage point 8: strength of balancing loops | Ch. 6 |
| 80% completion as the outcome, with assignment and follow-up treated only as leading indicators | Seeking the wrong goal: do not confuse effort with result | Ch. 5 |
| Hannah reopens premature closures | Rule beating: closing an action is not the same as fixing the fault | Ch. 5 |
| The Stabilise step | Drift to low performance: standards slide when nobody holds them absolute | Ch. 5 |
| Inside vs outside control table | Boundaries are drawn for the purpose of the discussion; the limiting factor may sit outside them | Ch. 4, Nonexistent Boundaries, Layers of Limits |

## The reusable pattern

1. Name the stock that represents unresolved risk or unfinished work, and make it countable.
2. Accept which flows you do not control; aim the design at the ones you do.
3. Split out the aged slice of each stock, with a threshold (7 days, 30 days).
4. Give each aged slice a target, an owner and a cadence. That is one balancing loop.
5. Put volume work on automation and judgement on people, with a human review of what the automation escalates.
6. Keep one outcome measure above the loop measures so that busy loops cannot pass for results.
7. Prove it on one portfolio, then return to check that it held before widening.
