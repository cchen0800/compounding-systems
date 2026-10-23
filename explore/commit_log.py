"""Label every change on each sample repo's main branch as agent-made or not.

A "change" is one commit on the main branch's first-parent line: a squash, a
merge of a pull request, or a direct push. Each is one step in the system's life.

A change counts as agent-made if any of four signals fires:
  pr       it came from a pull request that AIDev lists as agent-made
  trailer  its message has an agent sign-off line (e.g. "Co-Authored-By: Claude")
  author   an agent bot is the commit author
  branch   it merged a branch whose name starts with an agent prefix (codex/, cursor/, ...)

Writes data/interim/changes.parquet (one row per change).
explore/agent_share.py turns it into one agent share per repo.
"""
import os, re, subprocess, sys
from pathlib import Path
import duckdb, pandas as pd

CLONES = Path("data/raw/clones")
AIDEV_END = pd.Timestamp("2025-10-24", tz="UTC")  # last pull request in AIDev v4

TRAILER = re.compile(
    r"(co-authored-by:[^\n]*\b(claude|copilot|cursor|devin|jules|codex|openai|chatgpt|gemini|aider|windsurf)\b"
    r"|generated with \[?claude code|claude\.ai/code|chatgpt\.com/codex)", re.I)
BOT_NAME = re.compile(
    r"^(copilot|copilot-swe-agent\[bot\]|devin-ai-integration\[bot\]|google-labs-jules\[bot\]"
    r"|cursor ?agent|claude(\[bot\])?|codex|chatgpt-codex-connector\[bot\])$", re.I)
BOT_EMAIL = re.compile(
    r"(\+copilot@|devin-ai-integration|google-labs-jules|cursoragent@cursor\.com|noreply@anthropic\.com|@openai\.com)", re.I)
MERGE_PR = re.compile(r"^Merge pull request #(\d+) from (\S+)")
SQUASH_PR = re.compile(r"\(#(\d+)\)\s*$")
AGENT_BRANCH = re.compile(r"^[^/]+/(codex|cursor|copilot|devin|claude|jules)[/-]", re.I)

FMT = "%x1e%H%x1f%P%x1f%aI%x1f%an%x1f%ae%x1f%B%x1f"


def changes_for(repo_dir: Path, agent_prs: set) -> list:
    # --no-renames and GIT_NO_LAZY_FETCH keep git from downloading file contents:
    # the clones hold history and file names only.
    out = subprocess.run(
        ["git", "-C", str(repo_dir), "log", "--first-parent", "--diff-merges=first-parent",
         "--no-renames", "--name-only", f"--format={FMT}", "HEAD"],
        capture_output=True, text=True, errors="replace",
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1"}).stdout
    rows = []
    for rec in out.split("\x1e")[1:]:
        parts = rec.split("\x1f")
        if len(parts) < 7:
            continue
        sha, parents, date, name, email, msg, files = parts[:7]
        subject = msg.strip().split("\n", 1)[0]
        pr_num, branch = None, None
        if m := MERGE_PR.match(subject):
            pr_num, branch = int(m.group(1)), m.group(2)
        elif m := SQUASH_PR.search(subject):
            pr_num = int(m.group(1))
        sig_pr = pr_num is not None and pr_num in agent_prs
        sig_trailer = bool(TRAILER.search(msg))
        sig_author = bool(BOT_NAME.match(name.strip()) or BOT_EMAIL.search(email))
        sig_branch = bool(branch and AGENT_BRANCH.match(branch))
        rows.append({
            "sha": sha, "date": date, "n_parents": len(parents.split()),
            "author": name, "subject": subject[:200], "pr": pr_num,
            "files_changed": len([f for f in files.strip().split("\n") if f]),
            "sig_pr": sig_pr, "sig_trailer": sig_trailer,
            "sig_author": sig_author, "sig_branch": sig_branch,
            "agent": sig_pr or sig_trailer or sig_author or sig_branch,
        })
    return rows


def main():
    prs = duckdb.sql("SELECT current_name, number FROM 'data/interim/agent_prs_sample.parquet'").df()
    pr_sets = prs.groupby("current_name")["number"].apply(set).to_dict()
    names = Path("data/interim/sample_252.txt").read_text().split()
    all_rows = []
    for i, name in enumerate(names, 1):
        d = CLONES / f"{name.replace('/', '__')}.git"
        if not d.exists():
            print(f"missing clone: {name}", file=sys.stderr)
            continue
        for r in changes_for(d, pr_sets.get(name, set())):
            r["repo"] = name
            all_rows.append(r)
        if i % 25 == 0:
            print(f"{i}/{len(names)} repos read", file=sys.stderr)
    df = pd.DataFrame(all_rows)
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df["in_aidev_window"] = df["date"] <= AIDEV_END
    df.to_parquet("data/interim/changes.parquet")

    print(f"{len(df):,} changes across {df['repo'].nunique()} repos")


if __name__ == "__main__":
    main()
