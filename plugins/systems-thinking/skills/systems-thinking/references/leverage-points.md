# Leverage points

Chapter 6 of *Thinking in Systems* (`thinking-in-systems/06-leverage-points.md`) ranks twelve places to intervene in a system, from least to most effective. Use it to check whether a proposed change is working on the structure or only on its settings.

The order is a guide, not a law. The book says of it: “It is a tentative list and its order is slithery.”

## How to use the list

- Most effort goes to point 12, the weakest: “Numbers, the sizes of flows, are dead last on my list of powerful interventions. Diddling with the details, arranging the deck chairs on the Titanic. Probably 90—no 95, no 99 percent—of our attention goes to parameters, but there’s not a lot of leverage in them.”
- Knowing where the leverage is does not settle which way to push. Meadows reports Jay Forrester's observation that “although people deeply involved in a system often know intuitively where to find leverage points, more often than not they push the change in the *wrong direction*.” State the direction and the reason.
- For most operating problems the practical range is points 9 to 3: delays, loop strength, information, rules, self-organization and goals. Points 2 and 1 are about how people see the world; note them when they explain resistance, but they are rarely an action item.
- The closer to point 1, the more the system pushes back. Expect that and plan for it.
- An intervention is easier to act on when it names the stock, flow or loop it changes.

## The twelve, in the book's order

### 12. Numbers—Constants and parameters such as subsidies, taxes, standards

Changing a rate, a threshold or a budget without changing the structure. Worth doing when a parameter sits in a range that flips which loop dominates; otherwise low leverage.

- **Book example.** Debates over tax rates and the national debt, which absorb attention while the system keeps behaving the same way.
- **In operations.** Adding one more reviewer, moving an SLA from 10 days to 8, raising a budget line.

### 11. Buffers—The sizes of stabilizing stocks relative to their flows

A large stock relative to its flows steadies a system; a small one makes it responsive and fragile. Buffers are often physical and slow to change.

- **Book example.** A lake is steadier than a river; businesses adopted just-in-time inventories because occasional vulnerability is cheaper to them than constant inventory cost.
- **In operations.** Spare capacity, stock on hand, cash reserves, slack in a schedule.

### 10. Stock-and-Flow Structures—Physical systems and their nodes of intersection

How the stocks and flows are physically laid out. “Physical structure is crucial in a system, but is rarely a leverage point, because changing it is rarely quick or simple. The leverage point is in proper design in the first place.”

- **Book example.** The Hungarian road system, laid out so that cross-country traffic passed through central Budapest.
- **In operations.** The stages work must pass through, single points every item must cross, how sites or teams are organised. Get it right at design time.

### 9. Delays—The lengths of time relative to the rates of system changes

A delay that is long compared with how fast the stock changes causes overshoot and oscillation. Delays are often hard to shorten; slowing the rate of change so the delay matters less is the other option.

- **Book example.** The years needed to build a power plant against swings in electricity demand; the car dealership's inventory in Chapter 2.
- **In operations.** Monthly reporting on a stock that moves daily, lead times for parts, approval queues.

### 8. Balancing Feedback Loops—The strength of the feedbacks relative to the impacts they are trying to correct

A balancing loop needs an accurate reading of the stock, a clear goal and a response strong enough for the disturbance it faces. Loops kept for emergencies are easy to strip out as "waste" and are missed only when needed.

- **Book example.** A thermostat; markets, where price carries information between buyers and sellers; measures that strengthen such loops, including preventive medicine, the Freedom of Information Act and pollution taxes.
- **In operations.** An escalation that actually changes who acts, a review with authority to reassign, monitoring that triggers a response. Strengthen a loop that is outmatched by what it is correcting.

### 7. Reinforcing Feedback Loops—The strength of the gain of driving loops

Slow a runaway loop before trying to counter it. “Reducing the gain around a reinforcing loop—slowing the growth—is usually a more powerful leverage point in systems than strengthening balancing loops”.

- **Book example.** Population and economic growth rates; the "success to the successful" loops that progressive income tax, inheritance tax and universal public education are meant to weaken.
- **In operations.** A backlog that generates more work as it ages, attrition that raises workload that raises attrition, growth that outruns onboarding capacity.

### 6. Information Flows—The structure of who does and does not have access to information

Putting information where it changes a decision. “Missing information flows is one of the most common causes of system malfunction. Adding or restoring information can be a powerful intervention, usually much easier and cheaper than rebuilding physical infrastructure.”

- **Book example.** Dutch houses identical except for where the electric meter was installed: “electricity consumption was 30 percent lower in the houses where the meter was in the highly visible location in the front hall”.
- **In operations.** Making a stock visible to the people who can drain it, at the moment they decide. Adding a loop to a stock nobody watches belongs here: the book calls the Dutch meter “a new loop, delivering feedback to a place where it wasn’t going before.” Usually the cheapest strong intervention available, and the first place to look.

### 5. Rules—Incentives, punishments, constraints

The rules define scope, boundaries and degrees of freedom. “If you want to understand the deepest malfunctions of systems, pay attention to the rules and to who has power over them.”

- **Book example.** Constitutions, laws and contracts; the rules of the world trading system and who writes them.
- **In operations.** SLAs, definitions of done, who may close or reopen an item, what is rewarded. Check each new rule for how it could be beaten (see Rule Beating in `system-traps.md`).

### 4. Self-Organization—The power to add, change, or evolve system structure

The ability of a system to change its own structure: to learn, experiment and invent. It depends on variety and on room to try things.

- **Book example.** Biological evolution and technical advance; insisting on a single culture shuts down learning.
- **In operations.** Letting teams adapt the process within a stated purpose and spread what works.

### 3. Goals—The purpose or function of the system

Change what the system is for and everything below realigns. People inside a system often cannot say what its overall goal is.

- **Book example.** The corporation whose goal is “To grow, to increase market share”; and the observation that replacing people is low leverage except at the top, “where a single player can have the power to change the system’s goal.”
- **In operations.** Moving the stated aim from activity to outcome, such as from alerts reviewed to faults fixed.

### 2. Paradigms—The mind-set out of which the system—its goals, structure, rules, delays, parameters—arises

The shared, unstated assumptions from which goals, rules and structures follow. Hard to change in a society, though it can happen quickly in an individual.

- **Book example.** Thomas Kuhn on how paradigms shift: keep pointing at the anomalies and failures of the old one, and work with the people open to change.
- **In operations.** "Detection is the product" becoming "resolution is the product".

### 1. Transcending Paradigms

Holding any paradigm lightly, knowing that none is the whole truth. Included for completeness; not an intervention to recommend in a project plan.
