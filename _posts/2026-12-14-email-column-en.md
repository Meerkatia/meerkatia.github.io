---
layout: "post"
lang: "en"
project: "fons"
project_name: "fons"
title: "Same email, different column name, different result"
permalink: "/projects/fons/blog/email-column/"
alt: "/ko/projects/fons/blog/email-column/"
date: "2026-12-14 10:04:00 +0900"
description: "I gave fons 0.6.0 two CSVs with the same two synthetic addresses. Only the header changed. I counted literal addresses returned by the CLI."
---

I gave fons 0.6.0 two CSVs with the same two synthetic addresses. Only the header changed. I counted literal addresses returned by the CLI.

| Header | Default | Explicit mask |
|---|---:|---:|
| email | 0/2 | 0/2 |
| contact_ref | 2/2 | 0/2 |

The first row read `1,•••` under email and `1,a@example.invalid` under contact_ref. The value alone was insufficient to guarantee masking in this test.

## What changed the output

I added this source policy and reran the same query.

```yaml
policy:
  mask: [contact_ref]
```

Both addresses disappeared. IDs and row counts remained visible, which matters if membership itself is sensitive. When an export changes headers, compare the new names with the policy and test a synthetic record before granting access.

The [earlier agent test](/projects/fons/blog/ai-agent-database-pii-leak/) examined answers. This one measures CLI output with no model involved. Two fixtures cannot estimate a population leak rate. [Code and output](https://github.com/Meerkatia/meerkatia.github.io/tree/main/_demo/field)

---

**Six field notes**

1. [What should Claude Code catch in a one-line SQL review?](/projects/arche/blog/sql-review-key/)
2. Same email, different column name, different result
3. [Does running the sales pipeline twice double revenue?](/projects/de-arsenal/blog/second-run/)
4. [Release holds fell from 62 to 32 on the same 400 repositories](/projects/guardmeerkat/blog/release-verdicts/)
5. [Do Claude Code and Codex get the same skill?](/projects/arche/blog/same-skill/)
6. [We saved $1.75 in model costs. What if review took two extra minutes?](/projects/fons/blog/cost-per-answer/)
