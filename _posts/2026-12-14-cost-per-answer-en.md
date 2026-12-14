---
layout: "post"
lang: "en"
project: "fons"
project_name: "fons"
title: "We saved $1.75 in model costs. What if review took two extra minutes?"
permalink: "/projects/fons/blog/cost-per-answer/"
alt: "/ko/projects/fons/blog/cost-per-answer/"
date: "2026-12-14 10:00:00 +0900"
description: "We saved $1.75 in model costs. What if review took two extra minutes?"
---

How much do all four skills save? I went back to the 72% figure from our [Claude Code study](/projects/fons/blog/agent-token-benchmark/). Eight questions about application rules were each repeated three times.

| Setup | Correct | Model spend | Per correct answer |
|---|---:|---:|---:|
| Shell + sqlite3 + analysis code | 24/24 | $2.42 | $0.101 |
| fons without code | 0/24 | $1.88 | Undefined |
| fons + arche | 24/24 | $0.67 | $0.028 |

The middle setup saved 54 cents against the shell but delivered zero correct answers. The database alone could not explain which accounts counted as tests.

## What 105 seconds cost

The two equally accurate setups differed by $1.75. Assume reviewer time costs $60 an hour. Human time was not measured in that study.

```text
Break-even seconds = savings / hourly cost × 3,600
                   = 1.75 / 60 × 3,600 = 105
```

Two extra minutes across all 24 answers cost $2, leaving a net loss of 25 cents. Two minutes saved would bring total savings to $3.75.

## A better unit for four skills

Take one approved change from SQL review through release. Trace dependencies with arche, inspect sources with fons, compare results with de arsenal and review release risks with guardmeerkat. Record setup separately from repeat work. Include failed attempts, reviewer time and data processing charges under identical acceptance criteria.

The measured task only used two skills. The four-skill development cost remains unknown. [How session boundaries change token counts](/projects/fons/blog/token-savings-benchmark-trap/)

---

**Six field notes**

1. [What should Claude Code catch in a one-line SQL review?](/projects/arche/blog/sql-review-key/)
2. [Same email, different column name, different result](/projects/fons/blog/email-column/)
3. [Does running the sales pipeline twice double revenue?](/projects/de-arsenal/blog/second-run/)
4. [Release holds fell from 62 to 32 on the same 400 repositories](/projects/guardmeerkat/blog/release-verdicts/)
5. [Do Claude Code and Codex get the same skill?](/projects/arche/blog/same-skill/)
6. We saved $1.75 in model costs. What if review took two extra minutes?
