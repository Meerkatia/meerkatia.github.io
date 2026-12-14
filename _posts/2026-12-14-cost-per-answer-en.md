---
layout: post
series: field
lang: "en"
project: "fons"
project_name: "fons"
title: "How much review time does $1.75 in model savings buy?"
permalink: "/projects/fons/blog/cost-per-answer/"
alt: "/ko/projects/fons/blog/cost-per-answer/"
date: "2026-12-14 10:00:00 +0900"
description: "At an assumed $60 per hour, 105 seconds of extra review would offset the model savings across 24 answers."
---

The [Claude Code study](/projects/fons/blog/agent-token-benchmark/) used eight questions repeated three times per setup.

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
