# The cost equation (shared by every paper)

Every paper compares total cost, not payroll. Chris set the equation on 2026-10-21:

$$C_{total} = C_{labor} + C_{AI} + C_{rework} + C_{maintenance} + C_{risk}$$

## Rules for every comparison
- **Same lifetime.** Both sides count costs over the same number of months.
- **Same pass bar.** Both systems pass the same acceptance tests, the same security and reliability bar, and serve the same users. Without this, the cheaper side can win by quietly delivering less.

## What each term includes
- **Labor:** every person's hours. Price an SME's hours at what that time earns in their real job, not at their salary. Include the engineer hours that still check the work.
- **AI:** model costs to build and to run. A system that runs agents on live work pays this every month, not once.
- **Rework:** work redone because a requirement was wrong or a design failed.
- **Maintenance:** upkeep for the whole life of the system, including after the builder leaves or changes role.
- **Risk:** the chance of each failure times its cost. Examples: a security hole, a compliance miss, a wrong output that reaches a client, and the one person who understands the system leaving. These costs come late and rarely, so a short study undercounts them.

## Which papers use it
- **Micro 1** applies it to one workflow step: agent versus code.
- **Micro 3** applies it to one whole system: SME with AI versus a dev team.
- **Macro 1** sums it over many changes across time.
- **Macro 2** compares it with the value a system returns, to decide what is worth building at all.
