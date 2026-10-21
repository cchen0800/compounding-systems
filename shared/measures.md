# The measures

Draft, 2026-10-21. This file turns the words in `foundation.md` into numbers you can count. Every paper uses these definitions. Nothing here has touched real data yet.

## 1. Cumulative return (level 1)
The total return a system gives over a set time, counted in today's money.

$$R(H) = \sum_{t=1}^{H} \frac{V_t - C_t}{(1+r)^t}$$

- **$H$, the horizon:** 36 months. Also report 12 and 60, because the ranking of two systems can flip with the horizon.
- **$V_t$, value in month $t$:** hours of human work the system saved that month, times the hourly cost of that work. Add avoided errors only where a cost per error is known.
- **$C_t$, cost in month $t$:** the five costs in `shared/cost-equation.md`.
- **$r$, the discount rate:** 15% a year, so a dollar a year from now counts as about 87 cents today. Also report 5% and 30%. A small firm short on cash should use the high rate.
- **A dropped system** stops producing value, but every cost it already ran up still counts.

## 2. The size of a change (the unit of output)
A learning curve needs a unit of output, the way a factory counts airplanes. For software, the unit is a change of a known size.

| Option | Good | Bad |
|---|---|---|
| Lines changed | free to count | AI writes long code, so lines say little about value |
| Files touched | free to count | a big change can sit in one file |
| User-visible change points | close to what a user gets | needs a person or agent to label each change |
| Function points (a formal sizing standard) | well studied | slow and costly to count |

**Pick: user-visible change points.** Lines and files run alongside as a check. If all three tell the same story, good. If not, that is a finding.

**The rubric:**
- **1 point:** one small behavior changes. A label, a filter, a field.
- **3 points:** a new screen, report or workflow step.
- **9 points:** a new workflow or a new connection to another system.
- **Rework:** a fix to a change made earlier. It counts as cost, not as new output.

An agent labels each change from its commit message. Chris checks 30 labels picked at random. If he disagrees with more than 1 in 5, fix the rubric and label again.

## 3. The cost of a change
**Cost = person time × hourly cost + AI cost.**
- **Person time:** active minutes. Two sources, used as a check on each other. Claude session logs give the time between messages, with long gaps cut off. Git history gives sittings: commits less than 2 hours apart count as one sitting.
- **Hourly cost:** $150, Chris's rate card for fractional tech lead work. The curve's shape depends only on the mix of person time and AI cost, so the exact rate matters little.
- **AI cost:** tokens times the API list price on the day. Chris pays a flat monthly fee, so his own extra cost is near zero, but the list price is the true economic cost.
- **Rework cost** is tracked on its own line, so the share of effort spent fixing old work is visible.

## 4. Capacity (level 3)
**The hours of human work the system can take over each month, if every task it can do came in.** It differs from value: capacity is what the system *can* do, value is what it *did*.

To count it, list each workflow the system handles, its possible monthly volume, and the minutes it saves per run. The first look does not measure capacity. It comes later, for one system at a time.

## 5. The cost of the next unit of value
The thesis needs the cost of one more unit of *value*. Git and session logs give the cost of one more unit of *change*. The bridge is an assumption: **a change point adds about the same value no matter when it ships.** This is the weakest link in the first look. Test it later on a sample of changes, by estimating the hours each one saves.

## 6. The learning curve
Wright's law says the cost of the $n$th unit falls by a steady share each time total output doubles:

$$c_n = c_1 \cdot n^{-b}, \qquad \text{learning rate} = 1 - 2^{-b}$$

A learning rate of 20% means each doubling of total output cuts the cost per unit by a fifth.

**Two things can make the cost fall, and only one is the thesis.**
- **The system got better.** It built up parts and context that make the next change cheaper. This is the thesis.
- **The person or the tools got better.** Chris learned, and AI models improved from March to October 2026. This is real, but it is not the system.

**The test that separates them is a fresh start.** If the person or the tools got better, a new repo's first changes are cheap too. If the system built up capacity, a new repo starts expensive again and gets cheaper as it grows. With several repos running at the same time at different ages, one fit catches both:

$$\log c_i = a - b \log N_i + g \cdot t_i + \varepsilon_i$$

- **$N_i$:** the change points that repo had already shipped before change $i$. Its slope $b$ is the system effect.
- **$t_i$:** the calendar date. Its slope $g$ is the person and tools effect.
- **$\varepsilon_i$:** everything else.

**A blur to watch:** Chris's notes say sw_crm_3.0 reused CRM-2.5's code and docs. Reuse across repos looks like personal skill in this fit. A second pass treats related repos as one system and compares.

## 7. The decision rule, written before looking
Set before any data is pulled, so the data cannot move the goalposts.
- **Bends down:** the system learning rate is 5% or more per doubling, and the 90% range stays above zero.
- **Climbs (Lehman's reverse curve):** the rate is −5% or worse, and the 90% range stays below zero.
- **Flat or unclear:** anything else.
- **Report the person and tools effect ($g$) next to it,** whatever the verdict.

## 8. What the first look can and cannot show
- **Can show:** whether these measures work on real data, the rough shape of the curve, and how much of any fall belongs to the system versus the person and tools.
- **Cannot show:** whether agent-first building caused it, because there is no rival build. It also cannot show the result holds for others, because the one builder is a technical SME. And it measures cost only, not value.

## 9. Data and privacy

**Chris's repos are a weak test (Chris, 2026-10-21).** He learned AI development while building them, so his own learning would swamp anything the systems built up. Use them only to check that the measures work, not as evidence.

**Better sources, under review:**
- **Public repos built mostly by AI agents ("vibe coded"), Chris's idea.** One builder becomes thousands. AIDev (Li, Zhang and Hassan) holds about 930,000 pull requests written by five coding agents across 116,000 repos, up to August 2025: https://arxiv.org/abs/2602.09185. Commits with an agent's sign-off line find more. Catches: most are small and short-lived, so keep repos with at least 6 months and a few hundred commits, and note that the survivors are the successes. Public repos have no session logs, so effort comes from commit timing only. Their builders learn fast too, so use builders with several repos for the fresh-start test.
- **Decay signals from git alone.** Eick et al. (2001) found code decay in a telephone switch over 15 years: each change touched more files over time, modules broke down, and faults rose. These signals need no effort estimate, so they are a sturdier first measure on public data. TSE 27(1), 1-12. Status: listing seen.
- **A controlled agent test.** Give an agent with a fixed model the same sequence of tasks, with and without built-up notes and reusable parts. The model does not learn between sessions, so only the system can. A search on 2026-10-21 found no study that measures this, only vendor blogs.
- **Older baselines.** Banker and Slaughter (1997) found that batching small maintenance changes into larger releases could cut costs by about 36% at one bank. *Management Science* 43(12). https://doi.org/10.1287/mnsc.43.12.1709. Status: abstract seen.

**Chris's own repos, for the measure check only:**
- **Repos:** CRM-2.5 (634 commits, March to September 2026), sw_crm_3.0 (1,197 commits, May to August), CRM_SelfService (123, March to September), LeveragedLabs (105, May to October).
- **Left out:** deepseek-harness. Its 13,147 commits in ten weeks look automated. Check before using it.
- **Sherwood repos:** the agent reads commit messages and session logs on this laptop only. Only counts and labels go into this repo. No messages, code or deal details.

## Decisions for Chris
1. **Horizon and discount:** 36 months at 15% a year?
2. **Value:** hours saved times hourly cost as the main measure of value?
3. **Change size:** the 1, 3 and 9 point rubric?
4. **Repos:** the four above, with the three Sherwood ones read on this laptop only?
