"""Turn the labeled changes into one agent share per repo.

Reads data/interim/changes.parquet (from commit_log.py). Each change gets one of:
  agent    a coding agent or AI app builder made it (commit_log.py signals,
           plus AI app-builder bots such as Lovable's gpt-engineer-app[bot])
  routine  another bot: CI, dependency updates, scheduled data jobs
  other    everything else: people, and AI use that left no mark

The share leaves routine bots out: agent / (agent + other). Because AI use can
leave no mark, the share is a floor, not an exact figure.

Writes data/interim/agent_share.parquet.
"""
import duckdb

APP_BUILDERS = r"^(gpt-engineer-app\[bot\]|lovable-dev\[bot\]|v0\[bot\]|bolt-new\[bot\]|replit-agent\[bot\])$"
ROUTINE = r"(\[bot\]$|github-actions|dependabot|renovate|\bbot\b)"

con = duckdb.connect()
con.sql(f"""
  CREATE TABLE c AS
  SELECT *,
    CASE
      WHEN agent OR regexp_matches(author, '{APP_BUILDERS}', 'i') THEN 'agent'
      WHEN regexp_matches(author, '{ROUTINE}', 'i') THEN 'routine'
      ELSE 'other'
    END AS kind
  FROM 'data/interim/changes.parquet'
""")
con.sql("""
  COPY (
    SELECT c.repo,
      COUNT(*) AS changes,
      SUM((kind = 'agent')::INT) AS agent_changes,
      SUM((kind = 'routine')::INT) AS routine_changes,
      SUM((kind = 'agent')::INT) / NULLIF(SUM((kind <> 'routine')::INT), 0) AS agent_share_all,
      SUM((kind = 'agent' AND in_aidev_window)::INT)
        / NULLIF(SUM((kind <> 'routine' AND in_aidev_window)::INT), 0) AS agent_share_window,
      MIN(c.date) AS first_change, MAX(c.date) AS last_change,
      ANY_VALUE(s.created_at) AS repo_created,
      MIN(c.date) < ANY_VALUE(s.created_at)::TIMESTAMPTZ - INTERVAL 30 DAY AS imported
    FROM c JOIN 'data/interim/sample_252.parquet' s ON s.current_name = c.repo
    GROUP BY c.repo
  ) TO 'data/interim/agent_share.parquet' (FORMAT parquet)
""")
con.sql("COPY (SELECT * FROM c) TO 'data/interim/changes_labeled.parquet' (FORMAT parquet)")

a = "'data/interim/agent_share.parquet'"
print(con.sql(f"""
  SELECT COUNT(*) AS repos,
    SUM(imported::INT) AS imported,
    SUM((NOT imported AND agent_share_window >= 0.5)::INT) AS mostly_agent,
    SUM((NOT imported AND agent_share_window >= 0.8)::INT) AS agent_80,
    quantile_cont(agent_share_window, 0.5) FILTER (WHERE NOT imported) AS median_share_window
  FROM {a}
"""))
