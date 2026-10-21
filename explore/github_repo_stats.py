"""Fetch current GitHub stats for the AIDev candidate repos.

Candidates: not a fork, 30+ agent pull requests spread over 90+ days.
Reads the token from GH_TOKEN. Writes data/interim/github_stats.parquet.
"""
import json, os, time, urllib.request
import duckdb, pandas as pd

SRC = "data/interim/aidev_repo_summary.parquet"
OUT = "data/interim/github_stats.parquet"
BATCH = 25

cands = duckdb.sql(f"""
  SELECT full_name FROM '{SRC}'
  WHERE NOT coalesce(is_forked, false) AND agent_prs >= 30 AND agent_span_days >= 90
    AND full_name IS NOT NULL
""").df()["full_name"].tolist()

FIELDS = """
  nameWithOwner createdAt pushedAt isFork isArchived stargazerCount
  defaultBranchRef { target { ... on Commit {
    committedDate history(first: 0) { totalCount } } } }
"""

def query(batch):
    parts = []
    for i, full in enumerate(batch):
        owner, name = full.split("/", 1)
        parts.append(f'r{i}: repository(owner: {json.dumps(owner)}, name: {json.dumps(name)}) {{{FIELDS}}}')
    body = json.dumps({"query": "{" + "\n".join(parts) + "}"}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=body,
        headers={"Authorization": f"bearer {os.environ['GH_TOKEN']}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)

rows = []
for start in range(0, len(cands), BATCH):
    batch = cands[start:start + BATCH]
    data = query(batch).get("data") or {}
    for i, full in enumerate(batch):
        r = data.get(f"r{i}")
        if not r:
            rows.append({"full_name": full, "found": False}); continue
        tgt = (r.get("defaultBranchRef") or {}).get("target") or {}
        rows.append({"full_name": full, "found": True, "current_name": r["nameWithOwner"],
            "created_at": r["createdAt"], "pushed_at": r["pushedAt"], "archived": r["isArchived"],
            "stars_now": r["stargazerCount"], "last_commit": tgt.get("committedDate"),
            "commits": (tgt.get("history") or {}).get("totalCount")})
    time.sleep(0.5)

pd.DataFrame(rows).to_parquet(OUT)
print(f"{len(rows)} repos checked, {sum(r['found'] for r in rows)} still on GitHub")
