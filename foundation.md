# Foundation: the one question and the five levels

Set by Chris on 2026-10-21. Every paper and every new idea hangs off this file.

## The research question
> How should organizations design and prioritize software systems to maximize cumulative returns when implementation costs are rapidly declining?

The question keeps the interest in compounding systems, but it does not commit to any one method. Agent first, software later is one possible answer, not the premise.

## The five levels
The ideas in this repo are not rival theses. They sit at different levels of one argument. The conversation kept drifting because ideas from levels 3 to 5 got promoted to the central thesis.

| Level | What it covers | Ideas so far |
|---|---|---|
| **1. Objective** | what we try to maximize: the total return an organization gets from its software over time | maximize the cumulative return of software systems |
| **2. Economic shift** | why the problem matters now | AI makes code cheaper, so the limit moves toward deciding what to build |
| **3. Value creation** | what makes some systems worth far more than others | compounding software, reusable parts, built-up context |
| **4. Methods to choose and build better** | how to pick the right systems and build them well | requirements work, iteration, throughput, feedback loops |
| **5. Techniques** | specific ways to build | agent first/software later, agents that start other agents, tools that coordinate many agents |

## The test for every new idea
Does it say **what we maximize**, **what limits it**, or **how to choose and build better**? If it does none of these, park it.

## Compounding is a hypothesis
There is no proven theory of compounding software yet. There is a promising hypothesis: some design and organizational choices make later work cheaper and more valuable. The research tests that hypothesis. It does not assume it.

## Chris's candidate mechanism (2026-10-21)
> The objective is maximizing cumulative system returns. The mechanism is increasing productive capacity while reducing the incremental resources required to generate additional value.

- **The first sentence is level 1,** unchanged.
- **The second sentence is the yardstick for level 3,** not a cause by itself. More capacity at a lower cost per extra unit of value is close to the definition of a higher return. It gives two numbers to track over time: **capacity** (the value the system can produce per month) and **the cost of the next unit of value** (people, AI and upkeep).
- **With this yardstick, "compounding" means one thing:** the cost of the next unit of value falls as the system grows. Factories call this a learning curve (Wright's law): each time total output doubles, the cost per unit drops by a steady share, about 20% in Wright's 1936 airplane data. The test: do some software systems follow a learning curve, how steep is it, and when do they follow Lehman's reverse curve, where each change costs more?
- **The causes that bend the curve** (reuse, context, formalization, structured data) are separate level 3 hypotheses.

Status: Chris confirmed this reading on 2026-10-21. Source to check: Wright, T. P. (1936). "Factors affecting the cost of airplanes." *Journal of the Aeronautical Sciences* 3(4). Unchecked.

## Where the five papers sit

| Paper | Level | Why |
|---|---|---|
| Macro 2: what becomes worth building? | 1 and 2 | It is about choosing which systems to build, which is closest to the research question |
| Micro 3: can an SME with AI replace part of the dev team? | 2 | It asks who does the work once code is cheap |
| Macro 1: does each change get cheaper over time? | 3 | It tests the compounding hypothesis |
| Micro 2: does discovery with an agent pay for itself? | 4 | It is a method for choosing what to build |
| Micro 1: when should agent work become code? | 5 | It is a decision inside one technique |

## Open points (proposed by Claude, 2026-10-21, waiting on Chris)
- **Level 2 is a hypothesis too.** "Deciding what to build" is one candidate for the new limit. Others are the cost of a person checking AI output, connecting systems, and upkeep. Phrase level 2 as a question: when code is cheap, which limit binds first?
- **"Cumulative return" needs a measure.** Over what time span? Counted in today's money, where a dollar in five years is worth less than a dollar now? A team that only builds for the long term can run out of money before it collects. Without a measure, level 1 cannot rank two systems. **Proposed answer:** `shared/measures.md` section 1.
