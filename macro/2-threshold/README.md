# Macro 2. What becomes worth building?

**Level:** macro. Every process in an organization.
**Status:** waits for Micro 3. Claim from Chris, 2026-10-21.
**Depends on:** Micro 3 (the cost of building with an SME and AI), Micro 1 (the planned exit to real code).

## The question
AI does not only make software cheaper to build. It can make software worth building for processes that never justified a dev team. How many such processes are there, and do the new systems pay off?

## The claim
SME-directed AI development lowers the cost line enough that many processes cross it, and the new systems return more than their full cost.

## What would prove this wrong
The newly built systems return less than their full cost once errors and upkeep are counted, as many spreadsheet-era systems did.

## The rival
**The current way of working:** by hand, in email, in spreadsheets. Not a dev team, because the organization would never hire one for these processes.

## The model in plain words
A process is worth turning into software when the value it returns over its life is larger than its total cost. Line up every process by value. Only the ones above the cost line get software. If the cost line drops, every process between the old line and the new line becomes worth building.

With $N$ processes and $F$ the share worth less than a given amount, the number newly worth building is:

$$N_{new} = N \times \left[ F(C_{old}) - F(C_{new}) \right]$$

The count is large when many processes sit just under the old line. Most companies have many small, useful processes and few big ones, so that is likely.

## Two cautions
- **Total spend can rise.** When something gets cheaper, people often use so much more that total spend goes up. Measure net value: the value of the new systems minus their full cost, risk included.
- **This happened before.** Spreadsheets, Access databases and low-code tools let business users build their own software. They made thousands of small systems worth building. They also left errors nobody caught and systems nobody could fix after the builder left. Panko's reviews of spreadsheet audits report error rates that most organizations would not accept. Researchers call this field end-user software engineering (Ko et al., 2011).

## What may be different this time
A spreadsheet stays a spreadsheet. An agent-built system can have a planned exit: once its rules settle, engineers formalize it into reviewed code (Micro 1). If that holds, the method is end-user development with a built-in path to real software. That is the original part of this paper.

## Real data it needs
An inventory of one organization's processes: which ones have software, which run by hand or in spreadsheets, and roughly what each is worth. Before-and-after counts once SME-built tools arrive.

## Sources
- Panko, R. (1998). "What we know about spreadsheet errors." *Journal of End User Computing* 10(2). Status: unchecked. Sources disagree on the page numbers. Later review on arXiv: https://arxiv.org/abs/0802.3457.
- Ko, A. J., et al. (2011). "The state of the art in end-user software engineering." *ACM Computing Surveys* 43(3), article 21. https://doi.org/10.1145/1922649.1922658. Status: listing seen, full text not read.

## Files this paper will hold
`01-critique.md` → `02-prior-work.md` → `03-measures.md` → `04-equations.md` → `05-design.md` → `06-sim-design.md` → `sim/` → `paper/`
