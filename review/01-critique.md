# Step 1: Where the idea is weak

Draft for Chris, 2026-10-21. It reviews `proposal/overview.md` and looks for three things: claims with no support, logic that assumes its own answer, and words that overlap. Step 2 (prior work) checks the outside research in depth. This file uses outside sources only where a point depends on them.

## The short version
- **One word, two jobs.** "Compounding" names both the method and the result it hopes for. So a failure can always be explained away. Split the two.
- **Three big assumptions have no support.** Agents find requirements better than people do. Agent work is cheap to run and check. Reuse makes later changes cheaper. The usual finding in software is the opposite of the last one.
- **The strongest rival is missing.** In 2026 the fair rival is a normal team that writes code with AI. If AI makes code cheap to write and rewrite, waiting to write code is worth less.
- **Cheaper AI can fake the result.** Costs may fall because models get cheaper and better, not because the system built anything up.
- **About 25 terms describe about 6 ideas.** Pick one word per idea.
- **Seven topics is seven papers.** Center the first paper on one claim that can fail: when agent work should become code.
- **The proposal is already honest in the right places.** It calls the result a hypothesis, gives the rival the same powers, and says a simulation is not proof. Keep all three.

## 1. Where the argument assumes its own answer

**1.1 "Compounding" names the method and the result.**
Contribution 1 defines a compounding system as one that builds up *useful* capabilities while it manages their costs. If "useful" means "makes later work cheaper", the definition already holds the answer. A project that got more expensive simply "did not compound", so the idea can never fail.
**Fix:** Give each its own name. The *method* is a list of steps you can check were done. The *result* is "the cost of the next change falls over time". The question then becomes: does the method cause the result?

**1.2 The rule for turning agent work into code is "do it when it is worth it".**
The proposal says to code what is "economically justified" and leave the rest to AI. A rule that always picks the cheaper option cannot lose. Real people make this choice early, with little data, and get it wrong both ways. They code too soon and lock in a wrong rule, or they code too late and keep paying for the agent.
**Fix:** In the model, the method gets a concrete rule with real mistakes in it. Example: "turn a step into code after 30 runs in a row that the SME did not correct." Then test how wrong the rule can be before the method stops winning.

**1.3 The failure list doubles as an excuse list.**
The method includes "avoid premature formalization" and "prevent technical debt from overwhelming accumulated value". Those are goals, not steps. If the method includes "avoid every failure", then any failure means "you did not do the method right".
**Fix:** Write the method as fixed steps and freeze them before any test. A failure under the frozen steps counts against the idea.

**1.4 The feedback loop is assumed to push only one way.**
The proposal says the loop between single tasks and the whole system is meant to produce compounding returns. Systems thinking itself says a loop that drives growth usually meets a loop that slows it. (The textbook name is "limits to growth".) Here the slowing loops are easy to see: more parts mean more links to keep working, more notes to keep current, and more code to maintain.
**Fix:** Model both loops and ask which one wins, and when. The likely shape is fast gains early, then a cost that flattens or rises. The paper should find where the curve turns.

**1.5 A simulation returns what you put into it.**
If the code says "reuse cuts the cost of a change by 30%", the method wins. The proposal knows this, but the risk hides in the details.
**Fix:** Every number that drives the result becomes a dial. Each dial runs from "helps a lot" to "hurts". The output is a map of where the method wins and where it loses, not one verdict.

## 2. Claims with no support yet

**2.1 Agents find requirements better or cheaper than people do.**
The proposal gives no evidence. An agent sees what is written down and what it is shown. Much of how work really gets done lives in people's heads. So the agent's picture is the SME's picture plus the agent's own errors. It can never be better than the SME.
**Fix:** Treat discovery accuracy as a dial with a ceiling set by the SME. In real tests, score the agent's requirements against a known answer.

**2.2 A short discovery period sees the rare cases.**
Rare cases cost the most to get wrong, and they are the hardest to see. To have a 95% chance of seeing a case that happens once in 200 times, the agent must handle about 600 cases. A two-week pilot sees the common path and misses the edge cases.
**Fix:** Put this math in the model. Discovery time buys coverage of rare cases, and coverage has a price.

**2.3 Agent work is cheap enough to run before the code exists.**
"Pays now" assumes the agent's output is usable with little checking. In finance, health care and government, which are the proposal's own target markets, a person usually checks every output that touches a live system. Chris's own work systems follow that rule. If checking costs nearly as much as doing the work by hand, the agent phase pays little.
**Fix:** Put the checking cost and the cost of an agent mistake in the model.

**2.4 A pattern the agent repeats is a stable requirement.**
An agent can repeat a behavior because its instructions say so, not because the work is stable. The agent is also random: the same input can give a different output.
**Fix:** Define "validated" as a test: how many runs, checked by whom, against what answer.

**2.5 Turning the `.md` file into a `.py` file is cheap and keeps everything.**
A model quietly handles small cases that nobody wrote into its instructions. Code handles only what someone wrote. So the conversion can drop cases without anyone noticing. Afterward there are two descriptions of one rule, the instructions and the code, and they drift apart. Chris saw this himself: lessons kept only in prose still repeat as bugs (`~/context/identity.md`, 2026-10-20).
**Fix:** Count conversion errors and the upkeep of two descriptions in the model.

**2.6 Reuse makes the next change cheaper.**
The usual finding points the other way. Lehman (1980) found that a program used in the real world must keep changing, and its complexity grows unless someone spends work to cut it. A shared part ties all its users together, so changing it means checking every user. Metz (2016) argues that copied code is cheaper than a shared part that no longer fits.
**Fix:** Name the force that beats Lehman's trend. The two candidates are already in the proposal: new needs that look like old ones (workflow similarity), and parts that are loosely linked (low coupling). Where both are low, the idea should fail, and the paper should say so.

**2.7 Built-up context keeps its value.**
Context goes stale. Facts change, people leave, and notes describe last year's process. Stale context can be worse than none, because the agent trusts it.
**Fix:** Give context an upkeep cost and a rate of going stale.

**2.8 Reuse only spreads good things.**
If a wrong rule from a confused SME, or an agent error, gets coded and reused, the mistake now sits in many places and is hard to see. Mistakes can compound too.
**Fix:** Let errors spread through reuse in the model.

**2.9 Learning today's process leads to a better one.**
The agent learns how the work is done today. Hammer (1990) argued that big IT budgets disappointed because companies sped up old processes instead of redesigning them. The proposal lists "separate today's process from the best future process" but gives no step that does it.
**Fix:** Add the step, or drop the claim.

**2.10 Wrong requirements are the main cost.**
Better discovery saves only the cost that comes from wrong or missing requirements. If most cost comes from connecting systems, moving data, testing, approvals or office politics, discovery saves little.
**Fix:** Estimate that share from real projects. Chris's own CRM history can give one data point.

**2.11 The agent layer is stable.**
Models change, get retired, change price and change behavior. The agent-run part of a system has its own upkeep and its own surprise changes, which the proposal does not count. Sculley et al. (2015) showed that machine-learning systems are fast to build and costly to keep running, because changing one input can change everything. Agent-run workflows likely share this.
**Fix:** Give the agent layer its own upkeep cost and its own rate of surprise changes.

## 3. The missing rival: normal development with AI
This is the most serious gap. The proposal compares the method against "conventional iterative development". In 2026 the realistic rival is a normal team that interviews the SME and has an AI write the code directly. That team also gets cheap code.

The case for "agent first, code later" rests on one point: code written too early is expensive to undo. AI makes code cheap to write and rewrite, so that point gets weaker every year. The same trend that makes the method possible may make it unnecessary.

There is also an older cousin of the thesis. Kent Beck claimed in 1999 that Extreme Programming practices could keep the cost of change flat over a project's life. Secondary sources say he dropped the claim from the second edition because no study backed it. The thesis must say how its claim differs and what evidence it would accept. Step 2 covers this.

**Fix:** Test against four strategies, each with the same reuse, learning and refactoring:
- **Code first, by hand**: the classic baseline.
- **Code first, with AI**: the strong rival. If the method cannot beat this one, it does not matter.
- **Agent only, never code**: tests whether turning agent work into code pays at all.
- **Agent first, code later**: the method.

## 4. Two ways the numbers can lie
**Cheaper AI.** AI prices fall and models improve each year. If an agent-first system gets cheaper to change over two years, part of that comes free from better models, not from what the system built up.
**Fix:** In the simulation, hold model price and skill fixed, then turn on the yearly drop as a separate dial. In real data, compare against the "agent only" rival, which gets the same free gain.

**Smaller changes.** Later changes to an old system are often small tweaks. Cost per change falls just because the changes got smaller.
**Fix:** Measure cost per unit of change size, not per change. That needs a way to size a change, which is the hardest job in step 3.

## 5. Words that overlap

| Idea | Words the proposal uses | Use this word |
|---|---|---|
| Things built up that should make later work cheaper | compounding, reuse, accumulated capabilities, institutional knowledge, reusable infrastructure | two words: **reusable parts** (code, data, connections) and **context** (written knowledge) |
| Turning what the agent sees into a list of needs | operational discovery, requirements discovery, requirements synthesis, context aggregation, context distillation, context engineering | **discovery** |
| Turning agent work into code | progressive determinization, selective software formalization, formalization, `.md` to `.py` | **formalization**. "Progressive determinization" can stay as the paper's name for the idea, defined once. |
| Changing the system over time | evolutionary systems engineering, adaptation, continuous revision, feedback-driven development | **change**, and **cost of change** |
| One task versus the whole | systems thinking, micro-macro optimization, local versus global | **task level** and **system level** |
| What gets measured | value, long-term value, operational value, ROI, adaptation cost, marginal cost | **cost of the next change** (main measure) and **work done now** (short-term payoff). Drop "value" until step 3 defines it. |

Two words need more than a swap:
- **"Evolutionary"** needs many versions that compete and a test that picks the winner. One system changed by one designer is not evolution. Either make it real, where the agent tries several versions of a workflow and a test keeps the best, or drop the word. The real version is interesting and testable.
- **"Agent-first forward-deployed engineering"** (topic 7) is a way to sell a service, not a theory. The simulation cannot test it. Move it to the discussion section or a separate piece.

## 6. Too much for one paper
The proposal has seven topics and six contributions. Each topic is a research field of its own. A first paper that covers all seven goes deep on none, and a reviewer finds a gap in each.

**Recommendation:** build the first paper around one decision: for each step in a workflow, when should agent work become code? Three reasons:
- **It is the most original part.** Prototyping, process mining and agile discovery already cover much of the rest.
- **It is math.** On one side: agent cost per run, plus checking, plus mistakes. On the other: the cost to write the code, plus upkeep, plus the cost to rewrite it each time the need changes. Frequent change favors the agent. High volume and stable rules favor code. (In finance terms, staying with the agent keeps the option to change cheaply, so the choice is a "real option".)
- **It can fail cleanly.** A simple rule like "always code" or "never code" may match it.

Discovery and the build-up claim become later sections, or a second paper.

## 7. What already holds up
- **Hypothesis, not fact.** The proposal calls compounding a hypothesis.
- **Same powers for the rival.** It lets the baseline reuse, learn and adapt too.
- **Simulation is not proof.** It says real proof needs real project data.
- **Failure modes listed.** It even names "plain software may win".
- **Conditions, not yes or no.** It asks where the effect appears, disappears or reverses.

## 8. A sharper version: three claims that can each fail
On 2026-10-21 Chris split the thesis into five papers, and each claim now lives in its paper's README: A is Micro 2, B is Micro 1, C is Macro 1, and Chris's claim D became Micro 3 and Macro 2. This section is the version from before the split.

- **Claim A (discovery):** running real work through an agent with an SME before writing code cuts rework by more than the discovery costs. *Wrong if* the saved rework is smaller than the discovery cost, measured against "code first, with AI".
- **Claim B (when to code):** a stated rule for turning agent steps into code costs less in total than "always code" and "never code", across a stated range of change rates and volumes. *Wrong if* a simple rule matches or beats it across most of that range.
- **Claim C (build-up):** under the method, the cost per unit of change falls over time, or rises more slowly than the rival's, after removing cheaper AI and smaller changes. *Wrong if* the trend is the same or worse.

Each claim can fail alone. The paper still has a result if A fails and B holds.

## Decisions for Chris
1. **Split the word.** "Compounding" means the result only: the cost of the next change falls. Yes or no? **Applied in the split, 2026-10-21:** Macro 1 tests it as a result. Chris can still reverse it.
2. **Add the strong rival.** "Code first, with AI" becomes the main baseline. **Answered yes, 2026-10-21:** Chris's claim D uses an AI-assisted dev team as the rival.
3. **Narrow the first paper.** Center it on Claim B and move topic 7 (the service model) out. Yes or no? **Answered by the split, 2026-10-21:** Micro 1 goes first, and topic 7 moves to LeveragedLabs.
4. **"Evolutionary":** make it real (versions compete) or drop it? Still open. It now belongs to Macro 1.
5. **Word list:** adopt the table in section 5, or change it?

## Sources
- Lehman, M. M. (1980). "Programs, life cycles, and laws of software evolution." *Proceedings of the IEEE* 68(9), 1060-1076. https://ieeexplore.ieee.org/document/1456074. Status: listing and abstract seen, full text not read.
- Hammer, M. (1990). "Reengineering work: don't automate, obliterate." *Harvard Business Review*, July-August, 104-112. Status: listing seen, full text not read.
- Sculley, D., et al. (2015). "Hidden technical debt in machine learning systems." *NeurIPS 28*. https://proceedings.neurips.cc/paper/2015/file/86df7dcfd896fcaf2674f757a2463eba-Paper.pdf. Status: listing seen, full text not read.
- Beck, K. (1999). *Extreme Programming Explained*, 1st ed. Status: unchecked. The flat-cost claim and its removal come from secondary sources, for example https://www.mountaingoatsoftware.com/blog/the-cost-of-change-curve-is-outdated.
- Metz, S. (2016). "The wrong abstraction." https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction. Status: unchecked, seen only through secondary sources.
