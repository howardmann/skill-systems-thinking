# Worked example: the AI Governance Stack

CIM's AI Governance Stack is the house example of these ideas applied to an operations problem: priority building faults (P1-2) were being detected faster than they were being resolved. The facts and figures below come from CIM's "AI Governance Stack" material; the section "Why this is systems thinking" is this skill's reading of it against the book.

It shows one way the ideas combine and how far a full treatment can go. It is not a template: its stocks, thresholds and owners belong to this portfolio.

## 1. The problem, stated as behaviour over time

- Detection is not the gap. PEAK, CIM's fault detection and diagnostics (FDD) platform, surfaces faults, priorities and action updates across portfolios.
- Resolution is not keeping pace with detection. Each month across direct accounts: 16k alerts faulted across 340 sites, 6k+ actions updated across 540 assignees, overseen by 6 Customer Success Engineers (CSEs).
- The old operating model (monthly meetings, individual habits, ad hoc escalation, no SLAs, manual review of every P1-2 item) was built for lower volume and does not scale.

Stated this way the problem is a stock that keeps growing because its inflow outruns its outflow, with no loop strong enough to pull it back.

## 2. Boundary: what is inside the operating system

| Inside CIM's operating system (accountable) | Outside CIM's direct control (where the chain can stall) |
|---|---|
| Visibility of unresolved P1-2 operational risk | Contractor schedules and DDM (data-driven maintenance) time allocated |
| Alert and rule quality, tuning and feedback | Purchase approvals and maintenance budget |
| Responding to support queries and feedback | Unclear mechanical vs BMS (building management system) accountability |
| AI assurance review across P1-P3 | Parts availability and lead times |
| Escalation of stuck or unassigned items | FM (facility manager) willingness to engage with CIM |
| Governance cadence and portfolio reporting | Champions unable to unblock site teams |

Site operators and contractors own resolution. CIM owns the operating system around it: detection, assurance, escalation, governance.

## 3. The stock and its flows

| | |
|---|---|
| **Stock** | Unresolved operational risk: unassigned P1-2 alerts in fault, the overdue P1-2 action follow-up queue, reopened P1-2 overdue actions |
| **Inflow** | New and ageing P1-2 fault alerts; overdue open P1-2 actions; P1-2 actions reopened after the AI Agent's review |
| **Outflow** | Resolved P1-2 actions, driven by site teams and contractors and accelerated by the stack |

> The job of the system is to shrink the stock by speeding the outflow, while making stock visible at every level.

## 4. The system diagram

![AI Governance Stack](images/ai-governance-stack.png)

The elements are explained in `../diagram-elements.md`. What to notice:

- The top row is the work. Alerts become actions and actions get resolved, along the pipes.
- Each stock with a target is a slice of a stock that has waited too long, or that has been handed to the CS team. Splitting it out is what lets it carry a target.
- Each diamond is a decision point: it names who acts. The dotted signal into it is what they read. Out of a stock with a target that is the gap between the count and the target, marked Δ gap; with targets of zero the gap is the count. The solid pipe out of the diamond is the work they do and where that work goes.
- The AI Agent's review reads two things: resolved actions whose linked alerts are still in fault, and open or resolved actions that need support (the comments show an unhappy customer, or a question about rules or tuning). It reopens and reassigns those to the CS team. It does not read unassigned alerts.
- The CSE has two pipes out, because an action assigned to the CS team is either resolved or reassigned.

The same structure in Mermaid:

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#ffffff", "primaryBorderColor": "#1b1f2a", "primaryTextColor": "#1b1f2a", "lineColor": "#1b1f2a", "edgeLabelBackground": "#ffffff", "clusterBkg": "#ffffff", "clusterBorder": "#9aa0a6"}, "flowchart": {"curve": "linear"}}}%%
flowchart TB
  subgraph canvas[" "]
    direction TB
    na([New alerts]) ==> ua[Unassigned alerts] ==> nact([New actions]) ==> oa[Open actions] ==> ra([Resolve actions]) ==> res[Resolved actions]
    ua ==> a7([Ages past 7 days]) ==> s7["Unassigned P1-2 alerts > 7d<br/><b>◎ target 0 · weekly</b>"]:::target
    oa ==> a30([No update for 30 days]) ==> s30["Stale P1-2 actions > 30d<br/><b>◎ target 0 · monthly</b>"]:::target
    rcs([Reassign to CS team]) ==> scs["Actions assigned to CS team > 2d<br/><b>◎ target 0 · weekly</b>"]:::target
    s7 -. "Δ gap" .-> d1{"CSE<br/>triage"}
    d1 == "assigns an owner" ==> nact
    s30 -. "Δ gap" .-> d2{"AI Agent<br/>+ CSE"}
    d2 == "follows up" ==> ra
    oa -. "requiring support" .-> d3{"AI Agent<br/>review"}
    res -. "linked alerts still in fault, or requiring support" .-> d3
    d3 == "reopens, reassigns" ==> rcs
    scs -. "Δ gap" .-> d4{"CSE"}
    d4 == "resolves" ==> ra
    d4 == "reassigns" ==> oa
  end
  style canvas fill:#ffffff,stroke:none
  classDef target fill:#f6d5d5,stroke:#1b1f2a,stroke-width:4px;
```

## 5. The decision points

| Decision point | Reads | Target | Cadence | What it does |
|---|---|---|---|---|
| **CSE triage** | Unassigned P1-2 alerts in continuous fault for more than 7 days | 0 | Weekly | Assigns an owner or escalates the ownership gap, so alerts become actions |
| **AI Agent + CSE** | Open P1-2 actions more than 30 days old with no update in 30 days | 0 | Monthly | The AI Agent follows up; the CSE reviews every AI Agent comment on a P1-2 action |
| **AI Agent review** | Resolved actions whose linked alerts are still in fault; open and resolved actions that need support | None: a review, not a target | Scheduled | Reopens and reassigns to the CS team |
| **CSE** | Actions assigned to the CS team for more than 2 days | 0 | Weekly | Resolves the action, or reassigns it so it returns to open actions |

Assigning alerts and following up actions are leading indicators. The outcome measure sits above the loops: **80% monthly P1-2 completion**.

## 6. Who runs which loop: the four levels

| Level | Owner | Cadence | Job | AI or human |
|---|---|---|---|---|
| 1 Detect | PEAK platform (fault detection rules engine) | 24/7 real time | Detect faults, prioritise, notify site teams of P1-2 issues | AI |
| Site-owned: Approve | Site FM | As work arrives | Review, assign owner, approve work | Human |
| Site-owned: Action | Contractor and Site FM | As work arrives | Update, fix or close | Human |
| 2 Assure | PEAK AI Agent | Scheduled review | Review open and resolved actions, reopen actions closed while still in fault, reassign to the CS team, follow up overdue actions | AI |
| 3 Escalate | CIM CS Engineer | Daily / weekly | Review the AI Agent's escalations, triage P1-2 alerts unassigned for 7 days, clear actions assigned to the CS team | Human |
| 4 Govern | CIM CS Manager | Monthly | Report portfolio performance, escalate backlogs, recognise top performers, drive action | Human |

CIM's summary: "AI handles volume. Humans handle judgement. Governance keeps priority issues moving."

## 7. Measures

| Kind | Measure | Target |
|---|---|---|
| Outcome | P1-2 monthly completion rate | 80% |
| Stock with a target | P1-2 alerts unassigned in fault for more than 7 days | 0, weekly |
| Stock with a target | P1-2 actions older than 30 days with no update in 30 days | 0, monthly |
| Stock with a target | Actions assigned to the CS team for more than 2 days | 0, weekly |
| Context (flows) | Alerts faulted per month, actions updated per month, reviewers available | Tracked, not targeted |

## 8. How it was tested, and how it is kept from decaying

- **Proof run.** The QIC portfolio blitz showed that a focused operating rhythm reduces gaps and improves resolution performance.
- **Stabilise before scaling.** The rollout sequence is: QIC blitz → next portfolio blitz → *Stabilise: revisit QIC, hold gains* → major Australian portfolios → major direct accounts → partner playbook → extend to P3-5. The deck's reason: "When attention moves to the next portfolio, gains can decay. The Stabilise step revisits QIC and proves performance holds before we go wider."
- **Reporting loop.** Regular "the good, the bad and the ugly" reporting to senior stakeholders and operations teams.

## Why this is systems thinking

| Design choice | Principle from the book | Where |
|---|---|---|
| "We designed a new system, not another workflow": name the stock of unresolved risk and count it | A stock is the memory of the history of changing flows | Ch. 1, Bathtubs 101 |
| Shrink the stock by speeding the outflow, since inflow (faults occurring) is not CIM's to turn down | A stock can be changed through its outflow as well as its inflow | Ch. 1, Bathtubs 101 |
| Each decision point reads a stock, compares it with a target, and acts on a flow | A feedback loop runs from a stock, through decisions that depend on its level, back through a flow | Ch. 1, How the System Runs Itself |
| Explicit targets of zero aged items and 80% completion | A balancing loop needs a goal, set to compensate for the other drains on the stock | Ch. 2, thermostat |
| Weekly and monthly cadences instead of ad hoc escalation; AI review so information arrives while it is still useful | Delays in balancing loops cause overshoot and late correction; information can only affect future behaviour | Ch. 2, thermostat and car dealership; Ch. 4, Ubiquitous Delays |
| Making unresolved P1-2 risk visible at every level | Leverage point 6: information flows, who does and does not have access to information | Ch. 6 |
| SLAs and named owners per layer | Leverage point 5: rules; leverage point 8: strength of balancing loops | Ch. 6 |
| 80% completion as the outcome, with assignment and follow-up treated only as leading indicators | Seeking the wrong goal: do not confuse effort with result | Ch. 5 |
| The AI Agent reopens actions whose linked alerts are still in fault | Rule beating: closing an action is not the same as fixing the fault | Ch. 5 |
| The Stabilise step | Drift to low performance: standards slide when nobody holds them absolute | Ch. 5 |
| Inside vs outside control table | Boundaries are drawn for the purpose of the discussion; the limiting factor may sit outside them | Ch. 4, Nonexistent Boundaries, Layers of Limits |
