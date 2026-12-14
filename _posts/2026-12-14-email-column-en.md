---
layout: post
series: field
lang: "en"
project: "fons"
project_name: "fons"
title: "fons masked email but exposed the same address in contact_ref"
permalink: "/projects/fons/blog/email-column/"
alt: "/ko/projects/fons/blog/email-column/"
date: "2026-12-14 10:04:00 +0900"
description: "I changed one CSV header and counted the addresses returned by fons 0.6.0 before and after adding a source policy."
---

Both CSVs contained the same two synthetic addresses. I counted how many remained visible in each query.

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
