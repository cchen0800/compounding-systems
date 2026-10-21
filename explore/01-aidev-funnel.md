# First look: how many vibe-coded repos are big enough to study?

Run 2026-10-21. The question: how many public repos were built with AI coding agents from the start, and grew big and old enough to show a learning curve or decay?

## The answer
**252 repos.** Each was created in 2025 or later, got its first agent pull request within 30 days of creation, has 300+ commits, and ran 6+ months from creation to its last commit. The middle repo has 856 commits, 14 months of history and 157 agent pull requests.

## How the filter narrowed

| Repos left | Filter |
|---|---|
| 326,799 | all repos in AIDev v4 (agent pull requests from December 2024 to October 2025) |
| 287,672 | not a fork |
| 13,973 | 30+ agent pull requests |
| 1,578 | spread over 90+ days |
| 1,275 | still on GitHub today (302 were deleted or made private) |
| 841 | 6+ months from creation to last commit, and 300+ commits |
| 428 | created in 2025 or later |
| **252** | **first agent pull request within 30 days of creation** |
| 179 | first agent pull request within 7 days |

The step from 841 to 428 matters. Half the big repos are older projects that started using agents later. They show agents joining a human-built system, which is a different question from a system built by agents.

**Languages of the 252:** Python 67, TypeScript 48, JavaScript 47, HTML 17, Rust 15, other 58.

## What this sample cannot show yet
- **Who wrote most of the code.** A repo can have 150 agent pull requests and still be mostly human work. Next step: count the share of commits with an agent's mark.
- **A rival group.** AIDev holds only repos that used agents. A fair test needs hand-built repos from the same months, matched on language and size.
- **Claude Code and local Cursor use.** AIDev counts pull requests that an agent opened. Claude Code usually commits on the builder's own machine, so its work hides under the builder's name. Most of this sample is OpenAI Codex.
- **The dead repos.** 19% of the candidates are gone. The survivors are probably the more successful projects.

## How to rerun
1. `.venv/bin/python -I explore/aidev_repo_summary.py` reads 5 columns of the remote pull-request table (no full download) and the 19 MB repo table.
2. `GH_TOKEN=$(gh auth token --user cchen0800) .venv/bin/python -I explore/github_repo_stats.py` asks GitHub for each candidate's current commit count and dates.

Raw and interim data sit in `data/`, which git ignores.

## Source
Li, H., Zhang, H., and Hassan, A. E. AIDev dataset, v4 (cutoff November 2025), CC BY 4.0. https://huggingface.co/datasets/hao-li/AIDev. Paper: https://arxiv.org/abs/2602.09185.
