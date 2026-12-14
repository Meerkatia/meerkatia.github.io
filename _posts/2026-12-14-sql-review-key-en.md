---
layout: "post"
lang: "en"
project: "arche"
project_name: "arche"
title: "What should Claude Code catch in a one-line SQL review?"
permalink: "/projects/arche/blog/sql-review-key/"
alt: "/ko/projects/arche/blog/sql-review-key/"
date: "2026-12-14 10:05:00 +0900"
description: "A $20 coupon takes a $120 order to $100. A reviewer says the arithmetic checks out. Would you merge?"
---

A $20 coupon takes a $120 order to $100. A reviewer says the arithmetic checks out. Would you merge?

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

---

**Six field notes**

1. What should Claude Code catch in a one-line SQL review?
2. [Same email, different column name, different result](/projects/fons/blog/email-column/)
3. [Does running the sales pipeline twice double revenue?](/projects/de-arsenal/blog/second-run/)
4. [Release holds fell from 62 to 32 on the same 400 repositories](/projects/guardmeerkat/blog/release-verdicts/)
5. [Do Claude Code and Codex get the same skill?](/projects/arche/blog/same-skill/)
6. [We saved $1.75 in model costs. What if review took two extra minutes?](/projects/fons/blog/cost-per-answer/)
