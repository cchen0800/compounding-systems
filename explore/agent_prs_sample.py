"""List every AIDev agent pull request for the 252-repo sample.

Writes data/interim/agent_prs_sample.parquet: repo, PR number, agent, dates.
"""
import duckdb

PR_URL = "https://huggingface.co/datasets/hao-li/AIDev/resolve/main/all_pull_request.parquet"
con = duckdb.connect()
con.sql("INSTALL httpfs; LOAD httpfs;")
con.sql("""
  CREATE TABLE sample AS
  SELECT s.full_name, s.current_name, a.repo_id
  FROM 'data/interim/sample_252.parquet' s
  JOIN 'data/interim/aidev_repo_summary.parquet' a USING (full_name)
""")
con.sql(f"""
  COPY (
    SELECT s.current_name, p.number, p.agent, p.created_at, p.merged_at
    FROM read_parquet('{PR_URL}') p JOIN sample s ON s.repo_id = p.repo_id
  ) TO 'data/interim/agent_prs_sample.parquet' (FORMAT parquet)
""")
print(con.sql("SELECT COUNT(*) prs, COUNT(DISTINCT current_name) repos, SUM((merged_at IS NOT NULL)::INT) merged FROM 'data/interim/agent_prs_sample.parquet'"))
