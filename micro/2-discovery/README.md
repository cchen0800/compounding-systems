# Micro 2. Does discovery with an agent pay for itself?

**Level:** micro. One system, before its design is fixed.
**Status:** step 1 not started.
**Depends on:** nothing. **Feeds:** Macro 1.

## The question
Before anyone designs the software, an agent does the real work alongside the SME for a while. It sees the exceptions and the variations. Does that save more rework later than it costs now?

## The claim
Running real work through an agent with an SME before writing code cuts rework by more than the discovery costs.

## What would prove this wrong
- **Rework saved is smaller than discovery cost**, measured against a team that writes code first with AI and fixes it as it learns.
- **Cheap rewrites erase the gain.** If AI makes code cheap enough to rewrite, learning by shipping beats learning by watching.

## The rival
**Code first, with AI.** Interview the SME, ship fast, rewrite when wrong.

## The model in plain words
- **Discovery buys fewer wrong requirements** at the moment the design is fixed. Its cost is the SME's hours, the agent's fees, and the agent's mistakes on live work.
- **The agent's picture can never beat the SME's.** It is the SME's knowledge plus the agent's own errors.
- **Rare cases need many runs.** To have a 95% chance of seeing a case that happens once in 200 times, the agent must handle about 600 cases. The chance of seeing a case with rate $p$ at least once in $n$ cases is $1 - (1-p)^n$.
- **The gain depends on the cost of a late fix.** If a late fix costs little more than an early one, discovery buys little.

## Points from the umbrella critique
`review/01-critique.md` sections 2.1 (the SME limits the agent), 2.2 (rare cases), 2.3 (checking cost), 2.9 (copying today's process) and 2.10 (wrong requirements may be a small share of cost).

## Real data it needs
Rework records from comparable projects, some with discovery and some without. The share of total cost that came from wrong or missing requirements.

## Files this paper will hold
`01-critique.md` → `02-prior-work.md` → `03-measures.md` → `04-equations.md` → `05-design.md` → `06-sim-design.md` → `sim/` → `paper/`
