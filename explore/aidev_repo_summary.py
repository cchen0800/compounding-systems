"""Summarize AIDev agent pull requests per repo.

Reads only five columns of the remote pull-request table, joins the local
repo table, and writes one row per repo to data/interim/.
"""
import duckdb

PR_URL = "https://huggingface.co/datasets/hao-li/AIDev/resolve/main/all_pull_request.parquet"
REPOS = "data/raw/aidev/all_repository.parquet"
OUT = "data/interim/aidev_repo_summary.parquet"

con = duckdb.connect()
con.sql("INSTALL httpfs; LOAD httpfs;")
con.sql(f"""
COPY (
  WITH pr AS (
    SELECT repo_id, agent, state,
           TRY_CAST(created_at AS TIMESTAMP) AS created,
           merged_at IS NOT NULL AS merged
    FROM read_parquet('{PR_URL}')
  )
  SELECT r.full_name, r.is_forked, r.language, r.stars, r.forks,
         pr.repo_id,
         COUNT(*)                       AS agent_prs,
         SUM(merged::INT)               AS agent_prs_merged,
         MIN(created)                   AS first_agent_pr,
         MAX(created)                   AS last_agent_pr,
         date_diff('day', MIN(created), MAX(created)) AS agent_span_days,
         string_agg(DISTINCT agent, ',') AS agents
  FROM pr LEFT JOIN read_parquet('{REPOS}') r ON r.id = pr.repo_id
  GROUP BY ALL
) TO '{OUT}' (FORMAT parquet)
""")
print(con.sql(f"SELECT COUNT(*) repos, SUM(agent_prs) prs, MIN(first_agent_pr), MAX(last_agent_pr) FROM '{OUT}'"))
