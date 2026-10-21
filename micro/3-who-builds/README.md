# Micro 3. Can an SME with AI replace part of the dev team?

**Level:** micro. One system, built one of two ways.
**Status:** step 1 not started. Claim from Chris, 2026-10-21.
**Depends on:** nothing. **Feeds:** Macro 2.

## The question
The old way needs a chain of people to turn an SME's knowledge into software. A business analyst writes it down, a project manager runs the work, an architect designs it, and developers build it. Each handoff costs time and loses some meaning. Can the SME work with AI agents directly and skip part of that chain?

## The claim
In Chris's words: *Can SME-directed AI development deliver equivalent business functionality at a lower total lifecycle cost than a conventional AI-assisted development team?*

If it holds, three costs fall at once: translating the knowledge, engineering labor, and redoing the design.

## What would prove this wrong
With the same pass bar and all five costs in `shared/cost-equation.md` counted over the full lifetime, SME with AI costs the same or more than the AI-assisted team for most system sizes.

## The rival
**An AI-assisted dev team** that builds the same system to the same pass bar.

## Where each side likely wins

| Cost | SME with AI | AI-assisted dev team | What decides it |
|---|---|---|---|
| Labor | fewer people, but SME hours are expensive | more people | the SME's hours and what they are worth; engineer oversight hours |
| AI | higher, because agents run live work | lower, because AI is used mostly to build | agent runs before formalization |
| Rework from translation | lower, no handoffs | higher, three handoffs | how much meaning each handoff loses |
| Rework from design | likely higher | lower | system complexity and the SME's skill |
| Maintenance | unknown; the knowledge sits in one person and the agent's notes | shared by a team, with code review | how long the system lives |
| Risk | larger rare failures | smaller | how much engineering oversight remains |

The likely answer is a crossover. SME with AI wins on small, simple, short-lived systems. The team wins on large, linked, long-lived ones. The paper finds where the crossover sits, using the three conditions Chris named: system complexity, the SME's skill at guiding agents, and the oversight still needed.

## Real data it needs
Hours and costs for comparable systems built both ways. A measure of each SME's skill, reported with every case (see the bias rule in `CLAUDE.md`).

## Files this paper will hold
`01-critique.md` → `02-prior-work.md` → `03-measures.md` → `04-equations.md` → `05-design.md` → `06-sim-design.md` → `sim/` → `paper/`
