# compounding-systems: Chris's systems thesis

The research repo for the paper **"Compounding Systems: Agent First, Software Later."** The idea in one line: build systems that do useful work now and also leave parts behind that make each later change cheaper. The paper tests whether that is true, and when it stops being true.

The full proposal is in `proposal/overview.md`. Read it first. Do not edit it.

## The one hard rule
**Write no simulation code until Chris signs off on steps 1 to 6 below.** The proposal says so, and it is right: code written before the questions are sharp will answer the wrong question. When Chris signs off, write the date here.

Signed off: _not yet_

## The plan
Each step writes one file. A step is done when Chris has read it and said so.

| # | Step | Output | Status |
|---|---|---|---|
| 1 | **Attack the idea.** Find claims with no support, logic that assumes its own answer, and terms that overlap. | `review/01-critique.md` | draft 2026-10-21; decision 2 answered, 4 open |
| 2 | **Read what exists.** Compare the idea to domain-driven design, requirements engineering, process mining, evolutionary architecture, organizational learning, program synthesis and software product lines. Say plainly what is new and what is not. | `review/02-prior-work.md` | not started |
| 3 | **Define the measures.** Turn each fuzzy word (volatility, context quality, reuse, complexity, adaptation cost, value) into something you can count. | `model/03-measures.md` | not started |
| 4 | **Write the math.** State the equations. Mark every number that needs real-world data before anyone trusts it. | `model/04-equations.md` | not started |
| 5 | **Set up a fair fight.** Pick the baselines, state the predictions, and list what results would prove the thesis wrong. | `experiments/05-design.md` | not started |
| 6 | **Design the simulation on paper.** Parts, inputs, outputs, random seeds, and how someone else reruns it and gets the same numbers. | `experiments/06-sim-design.md` | not started |
| 7 | **Build and run it.** Only after sign-off. | `sim/` | blocked |
| 8 | **Write the paper.** | `paper/` | later |

## What the thesis words mean
The proposal invents or borrows these terms. Use the plain meaning in every notes file.
- **Compounding system**: a system where each build leaves reusable parts, so the next build costs less.
- **Agent first, software later**: an AI agent does the work first from written instructions. Real code comes only after the work is understood.
- **SME (subject matter expert)**: the person who knows how the work is really done today.
- **Progressive determinization**: turning an agent's repeated, checked judgment into fixed code, one piece at a time. The `.md` instructions become a `.py` program.
- **Adaptation cost**: what it costs to change the system when a requirement changes or a new one arrives. The thesis claims the cost of the *next* change falls over time.
- **Micro and macro**: micro is one task in one run. Macro is the whole set of workflows, the shared data and the architecture.
- **Known, latent, emergent requirements**: known means someone can say it now. Latent means it is true now but nobody has said it. Emergent means it does not exist yet.
- **Baseline**: the normal way of building software, which the new method has to beat.

Step 1 may find that some of these terms overlap or mean nothing measurable. If so, fix the list here.

## How to stay honest
- **Label every claim** as one of three kinds: an established finding (with a source), Chris's hypothesis, or our guess.
- **Check every citation.** Give author, year, title and a link. Never invent a reference. Mark anything you have not opened as unchecked.
- **Give both sides the same powers.** The baseline can also reuse code, learn and refactor. If the agent-first side wins only because the baseline is crippled, that is a bug in the setup, not a finding.
- **Report losses as loudly as wins.** The goal is to find where the idea works, where it breaks, and where plain old software wins.
- **A simulation shows how the model behaves under its assumptions.** It does not prove anything about real projects. Real proof needs real project data.
- **Keep built and planned apart.** Chris's own systems (Sherwood Workspace, the work repos with Claude skills, context-capital) can be case examples. Say what exists and what is only planned. No client names, deal data or internal details from Sherwood go in this repo.

## Writing rules
- Notes, reviews and plans follow Chris's plain-words rules in `~/.claude/CLAUDE.md`. A smart reader with no background must get each sentence on the first read.
- The paper draft may use field terms, but it gives the plain meaning first.
- No em dashes. A hook blocks them.

## Layout
```
hypotheses.md the live list of claims and what would prove each one wrong
proposal/     Chris's original proposal (frozen)
review/       steps 1 and 2: the attack on the idea and the prior work
model/        steps 3 and 4: the measures and the equations
experiments/  steps 5 and 6: the fair-fight design and the simulation design
sim/          step 7: simulation code (blocked until sign-off)
paper/        step 8: the draft
```
Folders appear when their step starts. Stack: Markdown now. The simulation will be Python; choose the version and libraries in step 6.

## Context graph

- **Domain:** self / skills, feeds ventures and recruiting · **Tier:** T2 (building) · **Deploy:** none (research)
- **Up:** `~/context/identity.md` (Design philosophy, the source of this idea) · **Map:** `~/context/INDEX.md` · **Router:** `~/.claude/CLAUDE.md`
- **Related:** `~/context-capital` (the "messy context is an asset" idea, built) · `~/LeveragedLabs` (agent-first forward-deployed engineering as a service) · `~/context/recruiting.md` (forward-deployed engineering roles)
