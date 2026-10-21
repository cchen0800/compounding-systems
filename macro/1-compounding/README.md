# Macro 1. Does each change get cheaper over time?

**Level:** macro. One organization's systems, across years of changes.
**Status:** waits for Micro 1 and Micro 2.
**Depends on:** Micro 1 (when steps become code), Micro 2 (what discovery buys).

## The question
This is the original thesis. Each build leaves reusable parts and written context behind. Do those make the next change cheaper, or does the growing system make it more expensive?

## The claim
Under the agent-first method, the cost per unit of change falls over time, or rises more slowly than the rival's.

## What would prove this wrong
After removing the two fake sources of savings below, the trend is the same as the rival's or worse.

## Two fake sources of savings to remove first
- **Cheaper AI.** Models get cheaper and better every year. Part of any saving comes free, not from what the system built up.
- **Smaller changes.** Later changes to an old system are often small tweaks. Measure cost per unit of change size, not per change.

## The rivals
Four strategies, each with the same reuse, learning and refactoring: code first by hand, code first with AI, agent only, and agent first then code.

## The model in plain words
Two loops pull against each other.
- **The loop that lowers cost:** reusable parts and context make the next build cheaper. This works only when new needs look like old ones (workflow similarity).
- **The loop that raises cost:** every new part adds links to keep working, code to maintain and notes that go stale. Lehman (1980) found this loop usually wins unless someone spends work to fight it.

The likely shape is fast gains early, then a cost that flattens or rises. The paper finds where the curve turns, and how that point moves with workflow similarity and coupling (how much one part breaks when another changes).

## Open question from the critique
Decision 4: "evolutionary" either becomes real here (the agent tries several versions of a workflow and a test keeps the best) or the word goes.

## Points from the umbrella critique
`review/01-critique.md` sections 1.1 (the word "compounding" now means this paper's result only), 1.4 (both loops), 1.5 (dials, not verdicts), 2.6 to 2.8 (reuse, stale context, spreading mistakes) and 4 (the fake savings).

## Real data it needs
Long histories of change cost: effort per change over years. Git histories can give change size and timing. Chris's own repos can give counts only, no content.

## Files this paper will hold
`01-critique.md` → `02-prior-work.md` → `03-measures.md` → `04-equations.md` → `05-design.md` → `06-sim-design.md` → `sim/` → `paper/`
