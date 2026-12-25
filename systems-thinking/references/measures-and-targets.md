# Measures and targets

Once the stocks, flows and loops are named, the measures follow from the structure. This is what turns a diagram into something a team can run. Text in curly quotes is verbatim from the book.

## What to measure

| Element | Measure | Example |
|---|---|---|
| Stock | Its level, now and as a trend | 412 open actions, up from 350 |
| Stock | Its age profile: how much has been there longer than a limit | 37 actions older than 30 days with no update |
| Flow | Rate in and rate out over the same period | 120 opened and 95 resolved this month |
| Stock ÷ outflow | Residence time: how long an item waits at the current rate | 412 ÷ 95 ≈ 4.3 months |
| Balancing loop | The target, and the gap between target and actual | Target 0 unassigned after 7 days, actual 12 |
| Balancing loop | Its delays: how old the information is when acted on, and how long the action takes to land | Reviewed weekly; contractor lead time 3 weeks |
| Reinforcing loop | Growth or decay rate, or doubling time | Backlog growing 6% a month |
| System | One outcome measure tied to its purpose | 80% of priority actions completed each month |

Net flow tells you direction before the stock does. If inflow exceeds outflow the stock is rising, however good this week's level looks.

## Setting a target that a loop can hold

A target is the goal of a balancing loop. For it to work, state all five:

1. **Stock** — exactly what is counted, including the threshold (older than 7 days, above priority 2).
2. **Target level** — a number.
3. **Owner** — the person or agent who acts on the gap.
4. **Cadence** — how often the stock is read. This is the loop's delay; make it short compared with how fast the stock changes.
5. **Action and flow** — what the owner does and which flow it changes.

Check the target against the drain it is fighting. In the book's thermostat example the room settles below the setting while heat leaks out, because the corrective flow only matches the leak once a gap has opened: “A stock-maintaining balancing feedback loop must have its goal set appropriately to compensate for draining or inflowing processes that affect that stock.” A team that can clear 20 items a week will not hold a backlog at zero against 30 arriving, whatever the target says.

## Choosing a threshold

An age threshold (older than 7 days, no update in 30) defines the slice of a stock that gets a target. Derive it from the case in hand:

- at least one review cycle long, so the owner has had a chance to act before an item counts as late;
- shorter than the time at which waiting starts to cost something the system cares about;
- different for different priorities if the cost of waiting differs.

The thresholds in the worked example are that portfolio's. Do not carry them into another problem without checking them against its cadence and cost of delay.

## Before there is a baseline

A new process has no history to set a target from.

- Aged slices can take a target of zero from the first day; zero needs no baseline.
- Run the outcome measure untargeted for one or two cycles, then fix the target at or above the best cycle and hold it there. Setting it from the average invites the drift described below.
- Say which numbers are provisional and when they will be fixed.

## When software or an AI agent runs a loop

Automation removes the capacity limit on reading a stock, which is why it is worth having. It also changes what the measures mean.

- **Its activity measure carries no information.** An agent reviews everything it is given, so "items reviewed" sits near 100% from the first day and rises only when there is more noise. Measure what its reviews changed: items assigned, reopened, resolved.
- **Anything it can close, it can shrink on paper.** If the agent can dismiss or close items, the stock can fall without the underlying problem being fixed. Have a person sample its dismissals and closures on a set cadence, and track the error rate found.
- **Give its escalations a human owner.** The agent handles volume; a named person handles judgement and reviews what it escalates. That review is itself a loop, with a stock (escalations awaiting review), a target and a cadence.
- **Verify the fix against the source data where possible.** A closed ticket is a claim. If the system can see whether the fault has actually stopped, use that as the outflow.

In the worked example these appear as the human review of every P1-2 comment the agent makes, the QA loop on false positives and reopened actions, and the agent reopening premature closures.

## Leading indicators and the outcome

Loop measures (items assigned, follow-ups sent, reviews completed) are leading indicators: they show the loops are running. The outcome measure shows whether the system is achieving its purpose. Keep one outcome measure above the loop measures and report them together, so activity cannot be mistaken for results.

The book's warning is direct: “Be especially careful not to confuse effort with result or you will end up with a system that is producing effort, not result.”

## Four ways measures go wrong

Each is a system trap from Chapter 5; see `system-traps.md`.

| Symptom | Trap | Guard |
|---|---|---|
| The number is met and the real problem remains | Seeking the wrong goal | Measure the result the system exists for, with effort measures clearly subordinate |
| The number is met by behaviour nobody intended (closing items early, reclassifying, splitting) | Rule beating | Ask how the measure could be satisfied without the purpose being served, then audit for exactly that |
| The target is quietly relaxed after each miss | Drift to low performance | Hold the standard absolute, or benchmark against the best result achieved |
| Only what is easy to count gets managed | Chapter 7: pay attention to what is important, not just what is quantifiable | Name the unmeasured quality explicitly and review it in words |

## A compact measures table

Use this shape in a deliverable. One row per target stock, then the outcome.

| Measure | Kind | Target | Owner | Cadence | If off target |
|---|---|---|---|---|---|
| Unassigned priority alerts older than 7 days | Target stock | 0 | Engineer on triage | Weekly | Assign or escalate the ownership gap |
| Priority actions older than 30 days without update | Target stock | 0 | Agent follows up, engineer reviews | Monthly | Follow up, reopen premature closures |
| Priority actions completed in the month | Outcome | 80% | Manager | Monthly | Report, escalate backlog, adjust the loops |

The worked example in `worked-example-ai-governance-stack.md` shows this table in use.
