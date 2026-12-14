---
layout: "post"
lang: "en"
project: "arche"
project_name: "arche"
title: "Do Claude Code and Codex get the same skill?"
permalink: "/projects/arche/blog/same-skill/"
alt: "/ko/projects/arche/blog/same-skill/"
date: "2026-12-14 10:01:00 +0900"
description: "Do Claude Code and Codex get the same skill?"
---

Before scoring a single answer I followed both installation paths at [one marketplace revision](https://github.com/Meerkatia/skills/tree/219f26c6f27d37ed7fb47bbdb12dc3f68dddfa60). Claude Code referenced pinned product commits. Codex referenced bundled plugin directories. I compared SHA-256 hashes of SKILL.md files under each skills directory.

| Plugin | Claude Code | Codex | Identical instructions |
|---|---:|---:|---|
| arche | 1 | 1 | Yes |
| fons | 1 | 1 | Yes |
| de arsenal | 12 | 1 | No |
| guardmeerkat | 1 | 1 | Yes |

These are entry files. The counts cannot tell us how many tokens were loaded. Claude Code gets task-specific instructions for de arsenal while Codex gets one combined entry point. That does not imply a difference in supported tasks.

## Which comparison do we want?

A failed pipeline repair could reflect poor skill selection or poor execution after selection. Default installations measure both. To isolate reasoning, hold the instructions and tools constant and log actual invocation.

The planned [SQL review](/projects/arche/blog/sql-review-key/) uses arche, three fresh runs per agent with and without the skill, twelve runs in total. Score columns, paths and business judgment separately. Claude Code authentication was unavailable, so agent accuracy remains unmeasured. Matching instruction files also leave permissions, hooks and context uncontrolled.

[Hashes and scoring protocol](https://github.com/Meerkatia/meerkatia.github.io/tree/main/_demo/field)

---

**Six field notes**

1. [What should Claude Code catch in a one-line SQL review?](/projects/arche/blog/sql-review-key/)
2. [Same email, different column name, different result](/projects/fons/blog/email-column/)
3. [Does running the sales pipeline twice double revenue?](/projects/de-arsenal/blog/second-run/)
4. [Release holds fell from 62 to 32 on the same 400 repositories](/projects/guardmeerkat/blog/release-verdicts/)
5. Do Claude Code and Codex get the same skill?
6. [We saved $1.75 in model costs. What if review took two extra minutes?](/projects/fons/blog/cost-per-answer/)
