---
layout: "post"
lang: "en"
project: "de-arsenal"
project_name: "de arsenal"
title: "Does running the sales pipeline twice double revenue?"
permalink: "/projects/de-arsenal/blog/second-run/"
alt: "/ko/projects/de-arsenal/blog/second-run/"
date: "2026-12-14 10:03:00 +0900"
description: "The job finished but nobody got the notification. Is another run safe? The number I wanted to avoid was $318.98, twice the expected sales."
---

The job finished but nobody got the notification. Is another run safe? The number I wanted to avoid was $318.98, twice the expected sales.

I ran the csv-cleanup example in de arsenal 1.5.1 twice in the same directory, keeping all outputs in place.

| Stage | Rows | Unique orders | Sales |
|---|---:|---:|---:|
| CSV | 4 | 3 | $176.49 |
| First run | 3 | 3 | $159.49 |
| Second run | 3 | 3 | $159.49 |

Bob’s $17 order appeared twice in the input. The first run removed that duplicate. The next run left the three output measures unchanged.

## Two independent checks

A pipeline that simply overwrites the destination with the original CSV could pass a repeatability check while counting Bob twice. Check the first output against an expected total as well as comparing consecutive runs.

I queried every output Parquet file after each run with DuckDB, recording sales in cents.

```sql
SELECT COUNT(*), COUNT(DISTINCT id),
       CAST(ROUND(SUM(amount) * 100) AS BIGINT)
FROM 'data/clean/*.parquet'
```

This fixture has one row per order. A line-item feed needs a finer key. These three measures say nothing about an interrupted write, late corrections or payment retries. [Code and results](https://github.com/Meerkatia/meerkatia.github.io/tree/main/_demo/field) · [When totals hide errors](/projects/de-arsenal/blog/gift-orders/)

---

**Six field notes**

1. [What should Claude Code catch in a one-line SQL review?](/projects/arche/blog/sql-review-key/)
2. [Same email, different column name, different result](/projects/fons/blog/email-column/)
3. Does running the sales pipeline twice double revenue?
4. [Release holds fell from 62 to 32 on the same 400 repositories](/projects/guardmeerkat/blog/release-verdicts/)
5. [Do Claude Code and Codex get the same skill?](/projects/arche/blog/same-skill/)
6. [We saved $1.75 in model costs. What if review took two extra minutes?](/projects/fons/blog/cost-per-answer/)
