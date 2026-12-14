---
layout: post
series: field
lang: "en"
project: "arche"
project_name: "arche"
title: "Comparing the skill files shipped to Claude Code and Codex"
permalink: "/projects/arche/blog/same-skill/"
alt: "/ko/projects/arche/blog/same-skill/"
date: "2026-12-14 10:01:00 +0900"
description: "Three plugins shipped identical SKILL.md files. For de arsenal, Claude Code got 12 task entries and Codex got one combined entry."
---

I followed both installation paths at [marketplace revision 219f26c](https://github.com/Meerkatia/skills/tree/219f26c6f27d37ed7fb47bbdb12dc3f68dddfa60). I compared SHA-256 hashes of SKILL.md files in each plugin’s skills directory.

| Plugin | Claude Code | Codex | Identical instructions |
|---|---:|---:|---|
| arche | 1 | 1 | Yes |
| fons | 1 | 1 | Yes |
| de arsenal | 12 | 1 | No |
| guardmeerkat | 1 | 1 | Yes |

These are entry files. The counts cannot tell us how many tokens were loaded. Claude Code gets task-specific instructions for de arsenal while Codex gets one combined entry point. That does not imply a difference in supported tasks.

## Which comparison do we want?

A failed pipeline repair could reflect poor skill selection or poor execution after selection. Default installations measure both. To isolate reasoning, hold the instructions and tools constant and log actual invocation.

The planned [SQL review](/projects/arche/blog/sql-review-key/) uses arche, three fresh runs per agent with and without the skill, twelve runs in total. Score columns, paths and business judgment separately. Agent accuracy remains unmeasured. Matching instruction files also leave permissions, hooks and context uncontrolled.

[Hashes and scoring protocol](https://github.com/Meerkatia/meerkatia.github.io/tree/main/_demo/field)
