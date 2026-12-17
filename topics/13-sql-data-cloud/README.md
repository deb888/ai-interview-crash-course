# 13 — SQL, data & cloud

## Why interviewers ask it
AI engineers live on data: SQL for the warehouse, Python for the rest,
and cloud services for serving. Interviewers check you can actually
query the data your model will learn from.

## Key concepts (simple language)
- **SELECT / WHERE / GROUP BY / HAVING**: filter rows, group them, then
  filter the groups. WHERE runs before grouping, HAVING after.
- **JOINs**: INNER keeps only matching rows on both sides; LEFT keeps all
  rows from the left table and NULLs for missing matches. Most interview
  bugs are JOINs that silently duplicate rows.
- **Window functions**: `ROW_NUMBER()`, `RANK()`, `LAG()` compute over a
  sliding group of rows without collapsing them — "top 2 per category",
  "previous value", running totals.
- **CTEs (`WITH ...`)**: named subqueries that make a long query readable;
  use them instead of nested subqueries.
- **Indexes**: a lookup structure on a column; makes filtered queries
  fast, slows writes slightly, costs storage.
- **NULL handling**: NULL is not zero and not an empty string; `NULL =
  NULL` is not true — use `IS NULL`. Aggregates ignore NULLs.
- **Data warehouse vs lake**: warehouse = structured, queried with SQL
  (Snowflake, BigQuery, Databricks SQL); lake = raw files (S3, ADLS)
  that get structured later.
- **Cloud basics for AI**: object storage for data, managed vector search
  or a database with a vector extension, serverless/GPU compute for
  inference, secret managers for API keys — never keys in code.

## Must-know questions (one-line answers)
1. **INNER vs LEFT JOIN?** — INNER keeps only rows that match on both
   sides; LEFT keeps every left row, NULL where nothing matched.
2. **WHERE vs HAVING?** — WHERE filters rows before grouping; HAVING
   filters groups after aggregation.
3. **How do you get the top 2 per category?** — `ROW_NUMBER() OVER
   (PARTITION BY category ORDER BY score DESC)` then filter `rn <= 2`.
4. **Why does my JOIN return too many rows?** — A one-to-many match
   fans out rows; dedupe first or aggregate before joining.
5. **How do you handle NULLs?** — `IS NULL` / `IS NOT NULL` and
   `COALESCE(x, default)`; never compare with `= NULL`.
6. **What is a CTE and why use one?** — A named `WITH` block; it makes
   a long query readable and debuggable step by step.
7. **When do you add an index?** — On columns used in WHERE/JOIN/ORDER
   BY on big tables; it speeds reads and slows writes.
8. **Lake vs warehouse?** — Lake stores raw files cheaply; warehouse
   stores structured tables optimised for SQL analytics.

## Study links (verified Dec 2026)
- HF Datasets docs — loading, filtering and streaming tabular data:
  https://huggingface.co/docs/datasets
- HF LLM Course, Chapter 5 (Datasets library — data pipelines):
  https://huggingface.co/learn/llm-course
- HF Cookbook — data-pipeline and MLOps recipes:
  https://huggingface.co/learn/cookbook/en/index
- Note: HF has no SQL course — SQL is covered here with a real
  in-memory database (SQLite, stdlib), which is the same SQL dialect
  shape interviewers test.

## Run the demo
```bash
python3 demo.py
```
Real SQL on an in-memory SQLite database: joins, GROUP BY + HAVING,
a window function (top 2 orders per customer), and a CTE — with
asserts on every result.
