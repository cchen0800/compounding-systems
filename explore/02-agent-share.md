# Second look: which of the 252 repos did agents mostly build?

Run 2026-10-23. Follows `01-aidev-funnel.md`. The question: in each repo, what share of the changes did a coding agent make?

## The answer
**122 repos are mostly agent-built.** In each, coding agents made at least half of the changes to the main branch while the AIDev data covers it (to October 2025). In 52 of them, agents made 80% or more. Across all 236 usable repos, the middle repo is 53% agent-made.

The 122 are the sample for the learning-curve test. The middle one has 453 changes on its main branch and 14 months of history. 75 of them were still changing after July 2026. About 9 in 10 used only OpenAI Codex.

## How a change was labeled
A change is one step on the main branch: a merged pull request, a squash, or a direct push. 335,064 changes were read from 251 repos. One repo would not clone.

Each change got one of three labels:
- **Agent:** it came from a pull request that AIDev lists as agent-made, its branch name starts with an agent prefix such as `codex/`, its message has an agent sign-off line such as "Co-Authored-By: Claude", or an agent or AI app builder is the author (for example Lovable's `gpt-engineer-app[bot]`).
- **Routine bot:** another bot, such as GitHub Actions, Dependabot, Renovate, or a scheduled data job. 8% of changes. Left out of the share, because no person or coding agent made them.
- **Other:** people, plus any AI use that left no mark.

**Which signal caught what:** a branch name caught 35% of all changes, an AIDev pull request 30%, a sign-off line 6%, and a bot author 2%. A change can trip more than one.

## What was thrown out
- **15 copies of older projects.** Their first commit is older than the repo itself, so their history was imported. They were not born with agents.
- **One repo** that failed to clone.

## Spot check
Twenty random changes were read by hand. The agent labels were right: mostly merged `codex/...` branches. The "other" labels held real human work, routine bots the first rules missed, and some changes that were probably agent-made after October 2025 but left no mark.

## Limits
- **The share is a floor.** Claude Code, Cursor and Copilot in an editor often leave no mark, so their work counts as "other".
- **After October 2025 the share drops,** from 43% to 30% of changes. Part of that drop is real, and part is the missing AIDev pull-request list after the cutoff. The data cannot tell the two apart.
- **One agent dominates.** A result on this sample is mostly a result about Codex.
- **There is still no rival group** of hand-built repos from the same months.

## How to rerun
1. `explore/clone_sample.sh data/interim/sample_252.txt` makes history-only clones (about 1 GB).
2. `.venv/bin/python -I explore/agent_prs_sample.py` lists AIDev's agent pull requests for the sample.
3. `.venv/bin/python -I explore/commit_log.py` labels every main-branch change (about 9 minutes).
4. `.venv/bin/python -I explore/agent_share.py` adds the app-builder and routine-bot labels and writes one share per repo.
