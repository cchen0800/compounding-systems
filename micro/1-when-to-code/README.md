# Micro 1. When should agent work become code?

**Level:** micro. One step in one workflow.
**Status:** next up. Step 1 not started.
**Depends on:** nothing. **Feeds:** Macro 1, Macro 2.

## The question
An agent can do a workflow step by following written instructions. Later, someone can turn that step into fixed code. When is the switch worth it?

## The claim
A stated rule for when to switch costs less in total than "always code" and "never code", across a stated range of volumes and change rates.

## What would prove this wrong
- **A simple rule ties it.** "Always code", "never code" or "code after the 10th run" comes within a small margin across most of the range.
- **The choice rarely matters.** Nearly every real workflow step sits far on one side of the line, so no rule is needed.

## The rivals
- **Always code**, written with AI help.
- **Never code**: the agent runs the step forever.
- **Code after a fixed number of runs.**

## The model in plain words
Each month a step runs $n$ times, and its requirement changes $\lambda$ times.
- **Agent cost per month:** $n \cdot a + \lambda \cdot k_a$. Here $a$ is the cost of one agent run, including checking and expected mistakes. $k_a$ is the cost of updating the instructions after a change.
- **Code cost per month:** $n \cdot c + u + \lambda \cdot k_c + B/T$. Here $c$ is the cost of one code run (near zero), $u$ is upkeep, $k_c$ is the cost of rewriting code after a change, $B$ is the cost to build it, and $T$ is the months it lives.
- **Code wins when** $n(a - c) > u + \lambda(k_c - k_a) + B/T$. High volume and stable rules favor code. Frequent change favors the agent.

The hard part is that nobody knows $\lambda$ or the agent's error rate at the start. Waiting to learn them costs agent fees each month, but it avoids coding a wrong rule. That makes the switch a choice about when to give up the option to change cheaply. (The finance name is a "real option".) Falling AI prices make waiting more attractive, because $a$ drops each year.

## Points from the umbrella critique
`review/01-critique.md` sections 1.2 (the rule must make real mistakes), 2.4 (a repeated pattern is not proof of a stable rule), 2.5 (code can drop cases the agent handled), 2.11 (the agent layer has its own upkeep) and 6 (why this paper goes first).

## Real data it needs
Logs of agent-run steps: how often each runs, how often a person corrects it, and how often its instructions change. Chris's own repos with Claude skills can give counts. Counts only, no content.

## Files this paper will hold
`01-critique.md` → `02-prior-work.md` → `03-measures.md` → `04-equations.md` → `05-design.md` → `06-sim-design.md` → `sim/` → `paper/`
