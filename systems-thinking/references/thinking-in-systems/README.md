# Thinking in Systems — source text

Full text of Donella H. Meadows, *Thinking in Systems: A Primer*, edited by Diana Wright (Sustainability Institute, 2008; Earthscan edition, 2009), kept as the source material behind this skill. The two core guides at the skill root (`../../core-concepts.md`, `../../diagram-elements.md`) and the distilled guides one level up (`../system-traps.md`, `../leverage-points.md`, `../book-examples.md`) point back into these files.

The chapters are long, 4,000 to 17,000 tokens each and about 106,000 in all. Do not read one through. Find the section in the table below, search the chapter for its heading, and read that section.

## What is here

| File | Contents | Sections |
|---|---|---|
| [`00-introduction.md`](00-introduction.md) | Introduction: The System Lens | Interlude: The Blind Men and the Matter of the Elephant |
| [`01-the-basics.md`](01-the-basics.md) | Chapter 1: The Basics | More Than the Sum of Its Parts; Look Beyond the Players to the Rules of the Game; Bathtubs 101—Understanding System Behavior over Time; How the System Runs Itself—Feedback; Stabilizing Loops—Balancing Feedback; Runaway Loops—Reinforcing Feedback |
| [`02-a-brief-visit-to-the-systems-zoo.md`](02-a-brief-visit-to-the-systems-zoo.md) | Chapter 2: A Brief Visit to the Systems Zoo | One-Stock Systems (A Stock with Two Competing Balancing Loops—a Thermostat; A Stock with One Reinforcing Loop and One Balancing Loop—Population and Industrial Economy; A System with Delays—Business Inventory); Two-Stock Systems (A Renewable Stock Constrained by a Nonrenewable Stock—an Oil Economy; Renewable Stock Constrained by a Renewable Stock—a Fishing Economy) |
| [`03-why-systems-work-so-well.md`](03-why-systems-work-so-well.md) | Chapter 3: Why Systems Work So Well | Resilience; Self-Organization; Hierarchy; Interlude: Why the Universe Is Organized into Hierarchies—a Fable |
| [`04-why-systems-surprise-us.md`](04-why-systems-surprise-us.md) | Chapter 4: Why Systems Surprise Us | Beguiling Events; Linear Minds in a Nonlinear World; Interlude: Spruce Budworms, Firs, and Pesticides; Nonexistent Boundaries; Layers of Limits; Ubiquitous Delays; Bounded Rationality; Interlude: Electric Meters in Dutch Houses |
| [`05-system-traps-and-opportunities.md`](05-system-traps-and-opportunities.md) | Chapter 5: System Traps . . . and Opportunities | Policy Resistance—Fixes that Fail; The Tragedy of the Commons; Drift to Low Performance; Escalation; Success to the Successful—Competitive Exclusion; Shifting the Burden to the Intervenor—Addiction; Rule Beating; Seeking the Wrong Goal; Interlude: The Goal of Sailboat Design |
| [`06-leverage-points.md`](06-leverage-points.md) | Chapter 6: Leverage Points—Places to Intervene in a System | 12. Numbers—Constants and parameters such as subsidies, taxes, standards; 11. Buffers—The sizes of stabilizing stocks relative to their flows; 10. Stock-and-Flow Structures—Physical systems and their nodes of intersection; 9. Delays—The lengths of time relative to the rates of system changes; 8. Balancing Feedback Loops—The strength of the feedbacks relative to the impacts they are trying to correct; 7. Reinforcing Feedback Loops—The strength of the gain of driving loops; 6. Information Flows—The structure of who does and does not have access to information; 5. Rules—Incentives, punishments, constraints; 4. Self-Organization—The power to add, change, or evolve system structure; 3. Goals—The purpose or function of the system; 2. Paradigms—The mind-set out of which the system—its goals, structure, rules, delays, parameters—arises; 1. Transcending Paradigms |
| [`07-living-in-a-world-of-systems.md`](07-living-in-a-world-of-systems.md) | Chapter 7: Living in a World of Systems | Get the Beat of the System; Expose Your Mental Models to the Light of Day; Honor, Respect, and Distribute Information; Use Language with Care and Enrich It with Systems Concepts; Pay Attention to What Is Important, Not Just What Is Quantifiable; Make Feedback Policies for Feedback Systems; Go for the Good of the Whole; Listen to the Wisdom of the System; Locate Responsibility in the System; Stay Humble—Stay a Learner; Celebrate Complexity; Expand Time Horizons; Defy the Disciplines; Expand the Boundary of Caring; Don’t Erode the Goal of Goodness |
| [`08-appendix.md`](08-appendix.md) | Appendix | System Definitions: A Glossary; Summary of Systems Principles (Systems; Stocks, Flows, and Dynamic Equilibrium; Feedback Loops; Shifting Dominance, Delays, and Oscillations; Scenarios and Testing Models; Constraints on Systems; Resilience, Self-Organization, and Hierarchy; Source of System Surprises; Mindsets and Models); Springing the System Traps (Policy Resistance; The Tragedy of the Commons; Drift to Low Performance; Escalation; Success to the Successful; Shifting the Burden to the Intervenor; Rule Beating; Seeking the Wrong Goal); Places to Intervene in a System (in increasing order of effectiveness); Guidelines for Living in a World of Systems; Model Equations (Chapter One; Chapter Two) |
| [`09-bibliography.md`](09-bibliography.md) | Bibliography of Systems Resources | Systems Thinking and Modeling; Systems Thinking and Business; Systems Thinking and Environment; Systems Thinking, Society, and Social Change |

Front matter (title pages, publisher details, dedication, contents, notes from the author and editor), running headers, the acknowledgments, author biography and index are left out. Chapter endnotes are attached to the chapter they belong to as footnotes.

## Reading conventions

- `> **Bold lead-in.** …` blockquotes are the book's margin call-outs: each restates one systems principle. The same principles are collected in `08-appendix.md` under "Summary of Systems Principles".
- `> **TITLE** …` blockquotes with an upper-case title are the book's shaded boxes (THINK ABOUT THIS, THE TRAP / THE WAY OUT, notes on reading graphs).
- Blockquotes ending in an attribution line are epigraphs and quoted passages.
- Terms in **bold** in the running text are defined in the glossary in `08-appendix.md`.
- Each figure appears as the original image from the book followed by its caption. Stock-and-flow structure diagrams are also redrawn as Mermaid directly under the image; behaviour-over-time graphs are kept as images only.

## Diagram notation used in the Mermaid redraws

The redraws follow the book's conventions as closely as Mermaid allows.

| In the book's drawing | Meaning | Mermaid |
|---|---|---|
| Box | Stock | `[name]` rectangle |
| Pipe with a faucet | Flow | Thick arrows `==>` through a `([name])` pill that names the flow |
| Cloud | Source or sink outside the system boundary | `((☁))` |
| Unboxed label | Variable, goal or parameter that informs a flow | `(name)` plain label |
| Thin curved arrow that starts from a small circle | Information link | Dotted arrow `-.->` |
| B or R inside a loop | Balancing or reinforcing loop | `B` or `R` on the link that closes the loop |

Mermaid cannot draw the small circle where an information link leaves its source, so a dotted arrow stands for the link. The original image above each redraw shows the book's exact drawing.

## Figure index

| Figure | File | Caption | Form |
|---|---|---|---|
| [Figure 1](figures/fig-01.png) | `01` | **Figure 1. How to read stock-and-flow diagrams.** In this book, stocks are shown as boxes, and flows as arrow-headed “pipes” leading into or out of t… | structure diagram (image + Mermaid) |
| [Figure 2](figures/fig-02.png) | `01` | A stock of minerals depleted by mining. | structure diagram (image + Mermaid) |
| [Figure 3](figures/fig-03.png) | `01` | A stock of water in a reservoir with multiple inflows and outflows. | structure diagram (image + Mermaid) |
| [Figure 4](figures/fig-04.png) | `01` | A stock of lumber linked to a stock of trees in a forest. | structure diagram (image + Mermaid) |
| [Figure 5](figures/fig-05.png) | `01` | The structure of a bathtub system—one stock with one inflow and one outflow. | structure diagram (image + Mermaid) |
| [Figure 6](figures/fig-06.png) | `01` | Water level in a tub when the plug is pulled. | graph (image) |
| [Figure 7](figures/fig-07.png) | `01` | Constant outflow, inflow turned on after 5 minutes, and the resulting changes in the stock of water in the tub. | graph (image) |
| [Figure 8](figures/fig-08.png) | `01` | How to read a stock-and-flow diagram with feedback loops. Each diagram distinguishes the stock, the flow that changes the stock, and the information l… | structure diagram (image + Mermaid) |
| [Figure 9](figures/fig-09.png) | `01` | Energy level of a coffee drinker. | structure diagram (image + Mermaid) |
| [Figure 10](figures/fig-10.png) | `01` | A cup of coffee cooling (*left*) or warming (*right*). | structure diagram (image + Mermaid) |
| [Figure 11](figures/fig-11.png) | `01` | Coffee temperature as it approaches a room temperature of 18°C. | graph (image) |
| [Figure 12](figures/fig-12.png) | `01` | Interest-bearing bank account. | structure diagram (image + Mermaid) |
| [Figure 13](figures/fig-13.png) | `01` | Growth in savings with various interest rates. | graph (image) |
| [Figure 14](figures/fig-14.png) | `01` | Reinvestment in capital. | structure diagram (image + Mermaid) |
| [Figure 15](figures/fig-15.png) | `02` | Room temperature regulated by a thermostat and furnace. | structure diagram (image + Mermaid) |
| [Figure 16](figures/fig-16.png) | `02` | A cold room warms quickly to the thermostat setting. | graph (image) |
| [Figure 17](figures/fig-17.png) | `02` | A warm room cools very slowly to the outside temperature of 10°C. | graph (image) |
| [Figure 18](figures/fig-18.png) | `02` | The furnace warms a cool room, even as heat continues to leak from the room. | graph (image) |
| [Figure 19](figures/fig-19.png) | `02` | The furnace warms a cool room, even as heat leaks from the room and outside temperatures drop below freezing. | graph (image) |
| [Figure 20](figures/fig-20.png) | `02` | On a cold day, the furnace can’t keep the room warm in this leaky house! | graph (image) |
| [Figure 21](figures/fig-21.png) | `02` | Population governed by a reinforcing loop of births and a balancing loop of deaths. | structure diagram (image + Mermaid) |
| [Figure 22](figures/fig-22.png) | `02` | Population growth if fertility and mortality maintain their 2007 levels of 21 births and nine deaths per 1,000 people. | graph (image) |
| [Figure 23](figures/fig-23.png) | `02` | Population decline if fertility remains at 2007 level (21 births per 1,000) but mortality is much higher, 30 deaths per 1,000. | graph (image) |
| [Figure 24](figures/fig-24.png) | `02` | Population stabilizes when fertility equals mortality. | graph (image) |
| [Figure 25](figures/fig-25.png) | `02` | Three possible behaviors of a population: growth, decline, and stabilization. | graph (image) |
| [Figure 26](figures/fig-26.png) | `02` | Shifting dominance of fertility and mortality loops. | graph (image) |
| [Figure 27](figures/fig-27.png) | `02` | Like a living population, economic capital has a reinforcing loop (investment of output) governing growth and a balancing loop (depreciation) governin… | structure diagram (image + Mermaid) |
| [Figure 28](figures/fig-28.png) | `02` | Growth in capital stock with changes in the lifetime of the capital. In a system with output per unit capital ratio of 1:3 and an investment fraction … | graph (image) |
| [Figure 29](figures/fig-29.png) | `02` | Inventory at a car dealership is kept steady by two competing balancing loops, one through sales and one through deliveries. | structure diagram (image + Mermaid) |
| [Figure 30](figures/fig-30.png) | `02` | Inventory on the car dealership’s lot with a permanent 10-percent increase in consumer demand starting on day 25. | graph (image) |
| [Figure 31](figures/fig-31.png) | `02` | Inventory at a car dealership with three common delays now included in the picture—a perception delay, a response delay, and a delivery delay. | structure diagram (image + Mermaid) |
| [Figure 32](figures/fig-32.png) | `02` | Response of inventory to a 10-percent increase in sales when there are delays in the system. | graph (image) |
| [Figure 33](figures/fig-33.png) | `02` | The response of orders and deliveries to an increase in demand. *A* shows the small but sharp step up in sales on day 25 and the car dealer’s “perceiv… | graph (image) |
| [Figure 34](figures/fig-34.png) | `02` | The response of inventory to the same increase in demand with a shortened perception delay. | graph (image) |
| [Figure 35](figures/fig-35.png) | `02` | The response of inventory to the same increase in demand with a shortened reaction time. Acting faster makes the oscillations worse! | graph (image) |
| [Figure 36](figures/fig-36.png) | `02` | The response of inventory to the same increase in demand with a slowed reaction time. | graph (image) |
| [Figure 37](figures/fig-37.png) | `02` | Economic capital, with its reinforcing growth loop constrained by a nonrenewable resource. | structure diagram (image + Mermaid) |
| [Figure 38](figures/fig-38.png) | `02` | Extraction (A) creates profits that allow for growth of capital (B) while depleting the nonrenewable resource (C). The greater the accumulation of cap… | graph (image) |
| [Figure 39](figures/fig-39.png) | `02` | Extraction with two times or four times as large a resource to draw on. Each doubling of the resource makes a difference of only about fourteen years … | graph (image) |
| [Figure 40](figures/fig-40.png) | `02` | The peak of extraction comes much more quickly as the fraction of profits reinvested increases. | graph (image) |
| [Figure 41](figures/fig-41.png) | `02` | As price goes up with increasing scarcity, there is more profit to reinvest, and the capital stock can grow larger (B) driving extraction up for longe… | graph (image) |
| [Figure 42](figures/fig-42.png) | `02` | Economic capital with its reinforcing growth loop constrained by a renewable resource. | structure diagram (image + Mermaid) |
| [Figure 43](figures/fig-43.png) | `02` | Annual harvest (A) creates profits that allow for growth of capital stock (B), but the harvest levels off, after a small overshoot in this case. The r… | graph (image) |
| [Figure 44](figures/fig-44.png) | `02` | A slight increase in yield per unit of capital—increasingly efficient technology in this case—creates a pattern of overshoot and oscillation around a … | graph (image) |
| [Figure 45](figures/fig-45.png) | `02` | An even greater increase in yield per unit of capital creates a patterns of overshoot and collapse in the harvest (A), the economic capital (B), and t… | graph (image) |
| [Figure 46](figures/fig-46.png) | `03` | Even a delicate and intricate pattern, such as the Koch snowflake shown here, can evolve from a simple set of organizing principles or decision rules. | graph (image) |
| [Figure 47](figures/fig-47.png) | `04` | Revealing some of the stocks behind the clouds. | structure diagram (image + Mermaid) |
| [Figure 48](figures/fig-48.png) | `04` | More clouds. | structure diagram (image + Mermaid) |
| [Figure 49](figures/fig-49.png) | `04` | Examples of more clouds. These are systems in which a boundary or cloud should not stop you from thinking beyond the borders of the system, but start … | structure diagram (image + Mermaid) |
| [Appendix A1](figures/fig-a1.png) | `08` | Lookup graph for the model equations (no caption in the book) | graph (image) |
| [Appendix A2](figures/fig-a2.png) | `08` | Lookup graph for the model equations (no caption in the book) | graph (image) |
| [Appendix A3](figures/fig-a3.png) | `08` | Lookup graph for the model equations (no caption in the book) | graph (image) |
| [Appendix A4](figures/fig-a4.png) | `08` | Lookup graph for the model equations (no caption in the book) | graph (image) |
| [Appendix A5](figures/fig-a5.png) | `08` | Lookup graph for the model equations (no caption in the book) | graph (image) |
| [Appendix A6](figures/fig-a6.png) | `08` | Lookup graph for the model equations (no caption in the book) | graph (image) |
| [Appendix A7](figures/fig-a7.png) | `08` | Lookup graph for the model equations (no caption in the book) | graph (image) |
