# The claims this paper tests

The live list of claims. Each one says what result would prove it wrong. Claims A to C come from the step 1 critique (`review/01-critique.md`, section 8). Claim D comes from Chris (2026-10-21). Step 5 turns this list into the experiment design.

| Claim | In one line | Status |
|---|---|---|
| A | Discovery with an agent cuts rework by more than it costs | proposed |
| B | A stated rule for when agent work becomes code beats "always code" and "never code" | proposed |
| C | The cost of each change falls over time, or rises more slowly than the rival's | proposed |
| D1 | An SME working with AI builds the same system for less, over its life, than an AI-assisted dev team | proposed |
| D2 | Lower cost makes software worth building for processes that never justified a dev team | proposed |

## A. Discovery
Running real work through an agent with an SME before writing code cuts rework by more than the discovery costs.
*Wrong if* the saved rework is smaller than the discovery cost, measured against a team that writes code first with AI.

## B. When to code
A stated rule for turning agent steps into code costs less in total than "always code" and "never code", across a stated range of change rates and volumes.
*Wrong if* a simple rule matches or beats it across most of that range.

## C. Build-up
Under the method, the cost per unit of change falls over time, or rises more slowly than the rival's. The comparison removes two fake sources of savings first: cheaper AI models and smaller changes.
*Wrong if* the trend is the same or worse.

## D. Who builds it (Chris, 2026-10-21)
The old way needs a chain of people to turn an SME's knowledge into software. A business analyst writes it down, a project manager runs the work, an architect designs it, and developers build it. Each handoff costs time and loses some meaning. The claim: an SME who works directly with AI agents can do part of that chain, and three costs fall at once: translating the knowledge, engineering labor, and redoing the design.

D is two claims, because they need different rivals.

**D1. Same system, cheaper builder.** In Chris's words: *Can SME-directed AI development deliver equivalent business functionality at a lower total lifecycle cost than a conventional AI-assisted development team?* The rival is the AI-assisted team.

**D2. Software that was never worth building.** Lower cost changes which processes are worth turning into software at all. For those processes, the organization would never hire a dev team. So the rival is the current way of working: by hand, in email, in spreadsheets. Chris's bigger point lives here. Keep D1 and D2 apart, or a D1 result gets used to support a D2 claim.

### The cost equation

$$C_{total} = C_{labor} + C_{AI} + C_{rework} + C_{maintenance} + C_{risk}$$

Both sides use the same lifetime, and both systems must pass the same acceptance test. What each term must include:
- **Labor:** every person's hours. Price the SME's hours at what that time earns in their real job, not at their salary. Ten hours a week on software is ten hours not spent on the work only the SME can do. Include the engineer hours that still check the SME's system.
- **AI:** model costs to build and to run. The SME side runs agents on live work before any formalization, so its running cost is higher.
- **Rework:** work redone because a requirement was wrong or the design failed. The SME side loses less in translation. It may lose more to weak design, because most SMEs have never designed a system.
- **Maintenance:** upkeep for the whole life of the system, including after the SME leaves or changes role.
- **Risk:** the chance of each failure times its cost. Examples: a security hole, a compliance miss, a wrong output that reaches a client, and the one person who understands the system leaving. These costs come late and rarely, so a short study undercounts them.

**"Equivalent" needs a definition before any test:** the same acceptance tests, the same security and reliability bar, and the same users. Without it, the cheaper side can win by quietly delivering less.

### Where each side likely wins

| Cost | SME + AI | AI-assisted dev team | What decides it |
|---|---|---|---|
| Labor | fewer people, but SME hours are expensive | more people | the SME's hours and what they are worth; engineer oversight hours |
| AI | higher, because agents run live work | lower, because AI is used mostly to build | how many agent runs happen before formalization |
| Rework from translation | lower, no handoffs | higher, three handoffs | how much meaning each handoff loses |
| Rework from design | likely higher | lower | system complexity and the SME's skill |
| Maintenance | unknown; the knowledge sits in one person and the agent's notes | shared by a team, with code review | how long the system lives |
| Risk | larger rare failures | smaller | how much engineering oversight remains |

The likely answer is a crossover. SME + AI wins on small, simple, short-lived systems. The dev team wins on large, linked, long-lived ones. The paper should find where the crossover sits, as a function of the three conditions Chris named: system complexity, the SME's skill at guiding agents, and the oversight still needed.

### The threshold model for D2
A process is worth turning into software when the value it returns over its life is larger than its total cost. Line up every process in a company by value. Only the ones above the cost line got software. If SME + AI lowers the cost line, every process between the old line and the new line becomes worth building.

With $N$ processes, each with value $V$, and $F$ the share of processes worth less than a given amount, the number newly worth building is:

$$N_{new} = N \times \left[ F(C_{old}) - F(C_{new}) \right]$$

The count is large when many processes sit just under the old line. That is likely: most companies have many small, useful processes and few big ones.

Two cautions:
- **Total spend can rise.** When something gets cheaper, people often use so much more that total spend goes up. D2 predicts more software, not a smaller IT budget. Measure D2 by net value: the value of the new systems minus their full cost, risk included.
- **This has happened before.** Spreadsheets, Access databases and low-code tools let business users build their own software. They made thousands of small systems worth building. They also created the problems D must answer: errors nobody catches, and systems nobody can fix after the builder leaves. Panko's reviews of spreadsheet audits report error rates that most organizations would not accept. Researchers call this field end-user software engineering (Ko et al., 2011). D must say what is different this time.

**A possible answer links D to B.** A spreadsheet stays a spreadsheet forever. An agent-built system has a planned exit: once its rules are stable, engineers formalize it into reviewed code. If that holds, the method is end-user development with a built-in path to real software. That is a sharper and more original claim than "SMEs replace developers".

### Bias in our own evidence
Chris is not a typical SME. He knows the business and he also builds software. Results from his own projects show what a technical SME can do. They do not show what a typical operations manager can do. Measure the SME's skill and report it with every case.

### What would prove D wrong
- **D1** is wrong if, with equivalence enforced and all five costs counted over the full lifetime, SME + AI costs the same or more than the AI-assisted team for most system sizes.
- **D2** is wrong if the newly built systems return less than their full cost once errors and upkeep are counted, as many spreadsheet-era systems did.

## Sources
- Panko, R. (1998). "What we know about spreadsheet errors." *Journal of End User Computing* 10(2). Status: unchecked. Sources disagree on the page numbers. Later review on arXiv: https://arxiv.org/abs/0802.3457.
- Ko, A. J., et al. (2011). "The state of the art in end-user software engineering." *ACM Computing Surveys* 43(3), article 21. https://doi.org/10.1145/1922649.1922658. Status: listing seen, full text not read.
