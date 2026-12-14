---
layout: post
series: field
lang: "en"
project: "de-arsenal"
project_name: "de arsenal"
title: "Processing the same CSV twice left sales at $159.49"
permalink: "/projects/de-arsenal/blog/second-run/"
alt: "/ko/projects/de-arsenal/blog/second-run/"
date: "2026-12-14 10:03:00 +0900"
description: "I ran the de arsenal cleanup example twice without clearing the output directory and checked the order count and sales after each run."
---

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
