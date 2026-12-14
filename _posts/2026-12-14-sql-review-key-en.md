---
layout: post
series: field
lang: "en"
project: "arche"
project_name: "arche"
title: "Tracing a SQL discount through two reports with arche"
permalink: "/projects/arche/blog/sql-review-key/"
alt: "/ko/projects/arche/blog/sql-review-key/"
date: "2026-12-14 10:05:00 +0900"
description: "A scoring guide for SQL reviews based on four columns traced by arche."
---

A $20 coupon brings a $120 order down to $100. Here is the change under review.

```diff
- price AS amount
+ price - discount AS amount
```

## Try the review blind

Give the agent only the five [SQL views](https://github.com/Meerkatia/meerkatia.github.io/tree/main/_demo/impact). Leave the answer key outside its workspace. Ask for every downstream column carrying the value, both paths and one check before merging.

Running arche on the two commits gave these paths.

| Intermediate | Report |
|---|---|
| revenue.total | dashboard.sales |
| customer.spend | reporting.value |

An answer naming only the reports misses both aggregation points. An answer naming all four plus customer ID gets full recall but precision of 4/5. As a control, changing only region casing produced revenue.region and dashboard.label.

## The question before approval

Should both regional revenue and customer credit be net of discounts? If only one should change, editing a shared amount breaks the other metric. Score that judgment separately from tracing.

These are static analysis results. Claude Code scores with and without arche remain unmeasured. [Protocol and scoring key](https://github.com/Meerkatia/meerkatia.github.io/tree/main/_demo/field) · [Explore the example](/impact/)
