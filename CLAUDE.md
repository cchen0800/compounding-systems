# compounding-systems: Chris's systems thesis, as five small papers

The research repo for **"Compounding Systems: Agent First, Software Later."** The idea in one line: build systems that do useful work now and also leave parts behind that make each later change cheaper. The research tests whether that is true, and when it stops being true.

**Start with `foundation.md`.** It holds the one research question, the five levels every idea sits on, and the test for new ideas. Read it before the proposal. The full proposal is in `proposal/overview.md`. Do not edit it.

**Expansion is paused (Chris, 2026-10-21).** Do not add new theses or papers. Fit new ideas onto a level in `foundation.md`, or park them.

## The papers
On 2026-10-21 Chris split the thesis into small papers. **Micro** papers study one decision about one system. **Macro** papers study many systems, or one system over years. Each paper has one claim that can fail on its own, and its own folder with a README.

| Paper | Question | Level | Depends on | Status |
|---|---|---|---|---|
| **Macro 2** `macro/2-threshold/` | What becomes worth building? | 1, 2 | Micro 3, Micro 1 | waits |
| **Micro 3** `micro/3-who-builds/` | Can an SME with AI replace part of the dev team? | 2 | nothing | not started |
| **Macro 1** `macro/1-compounding/` | Does each change get cheaper over time? | 3 | Micro 1, Micro 2 | waits |
| **Micro 2** `micro/2-discovery/` | Does discovery with an agent pay for itself? | 4 | nothing | not started |
| **Micro 1** `micro/1-when-to-code/` | When should agent work become code? | 5 | nothing | not started |

**Order:** work from level 1 down. The measures are drafted in `shared/measures.md` (2026-10-21), waiting on Chris's 4 decisions. After that comes the first look at real data: the learning curve in Chris's own repos. The earlier plan put Micro 1 first; that came from treating a level 5 technique as the thesis.

**Not a paper:** topic 7 of the proposal, agent-first forward-deployed engineering, is a way to sell a service. It belongs in `~/LeveragedLabs`, built later on the results of Micro 3 and Macro 2.

## The one hard rule
**Write no simulation code for a paper until Chris signs off on that paper's steps 1 to 6.** Code written before the questions are sharp answers the wrong question. Record each sign-off date in the paper's README.

## The six steps, for every paper
Each step writes one file in the paper's folder. A step is done when Chris has read it and said so.
1. **Attack the idea.** Find claims with no support, logic that assumes its own answer, and words that overlap. `01-critique.md`
2. **Read what exists.** Say plainly what is new and what is not. `02-prior-work.md`
3. **Define the measures.** Turn each fuzzy word into something you can count. `03-measures.md`
4. **Write the math.** Mark every number that needs real-world data. `04-equations.md`
5. **Set up a fair fight.** Pick the rivals, state the predictions, and list what would prove the claim wrong. `05-design.md`
6. **Design the simulation on paper.** Parts, inputs, outputs, random seeds, and how someone else reruns it. `06-sim-design.md`

Then `sim/` (build and run, after sign-off) and `paper/` (the draft).

The umbrella critique of the whole proposal is `review/01-critique.md`. Each paper's README names the sections that apply to it, so its own step 1 starts from there.

## What the thesis words mean
Use the plain meaning in every notes file.
- **Compounding**: the cost of the next change falls over time. This is a *result*, tested in Macro 1, not the name of the method.
- **Agent first, software later**: the method. An AI agent does the work first from written instructions. Real code comes only after the work is understood.
- **SME (subject matter expert)**: the person who knows how the work is really done today.
- **Formalization**: turning an agent's repeated, checked work into fixed code. The `.md` instructions become a `.py` program. The proposal calls this "progressive determinization".
- **Discovery**: the agent doing real work alongside the SME, before the design is fixed, to find the real requirements.
- **Cost of change**: what it costs to change the system when a requirement changes or a new one arrives.
- **Micro and macro**: micro is one decision about one system. Macro is many systems, or one system over years.
- **Rival (baseline)**: the other way of doing it, which the method has to beat.

## How to stay honest
- **Label every claim** as one of three kinds: an established finding (with a source), Chris's hypothesis, or our guess.
- **Check every citation.** Give author, year, title and a link. Never invent a reference. Mark anything you have not opened as unchecked.
- **Give the rivals the same powers.** They can also reuse code, learn and refactor. If the method wins only because a rival is crippled, that is a bug in the setup, not a finding.
- **Report losses as loudly as wins.**
- **A simulation shows how the model behaves under its assumptions.** It does not prove anything about real projects.
- **Chris is not a typical SME.** He knows the business and he also builds software. Results from his projects show what a technical SME can do. Measure the SME's skill and report it with every case.
- **Keep built and planned apart.** Chris's own systems can be case examples. Say what exists and what is only planned. No client names, deal data or internal details from Sherwood go in this repo. Counts from his repos are fine; content is not.

## Writing rules
- Notes, reviews and plans follow Chris's plain-words rules in `~/.claude/CLAUDE.md`. A smart reader with no background must get each sentence on the first read.
- The paper drafts may use field terms, but each gives the plain meaning first.
- No em dashes. A hook blocks them.

## Layout
```
proposal/            Chris's original proposal (frozen)
review/              the umbrella critique of the whole proposal
shared/              what every paper uses: the cost equation and the measures
explore/             first looks at real data: scripts and a short note per look
data/                raw and interim data (git ignores it; scripts rebuild it)
micro/1-when-to-code/
micro/2-discovery/
micro/3-who-builds/
macro/1-compounding/
macro/2-threshold/
```
Stack: Markdown, plus Python 3.13 in `.venv` (duckdb, pandas) for data looks. Run scripts from the repo root with `.venv/bin/python -I`. Each paper chooses its simulation libraries in its step 6.

## Context graph

- **Domain:** self / skills, feeds ventures and recruiting · **Tier:** T2 (building) · **Deploy:** none (research) · **GitHub:** `cchen0800/compounding-systems` (private)
- **Up:** `~/context/identity.md` (Design philosophy, the source of this idea) · **Map:** `~/context/INDEX.md` · **Router:** `~/.claude/CLAUDE.md`
- **Related:** `~/context-capital` (the "messy context is an asset" idea, built) · `~/LeveragedLabs` (where the service version goes) · `~/context/recruiting.md` (forward-deployed engineering roles)
