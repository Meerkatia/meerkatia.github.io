---
layout: post
series: field
lang: "en"
project: "guardmeerkat"
project_name: "guardmeerkat"
title: "Why guardmeerkat issued 30 fewer release holds on the same code"
permalink: "/projects/guardmeerkat/blog/release-verdicts/"
alt: "/ko/projects/guardmeerkat/blog/release-verdicts/"
date: "2026-12-14 10:02:00 +0900"
description: "A second look at how the scanner handled public signup and invitation-only access in a sample of TypeScript repositories."
---

I revisited guardmeerkat’s [second evaluation](https://github.com/Meerkatia/guardmeerkat/blob/160813e43247ed7a5bf38e7e10877226613c5b43/benchmark/NOTES.md). The team revised the scanner and reassessed the same 400 public repositories.

| Scanner | Holds | Share |
|---|---:|---:|
| v0.1.0 | 62 | 15.5% |
| Revised rules | 32 | 8.0% |

## A question for the reviewer

Who can sign in? An employee directory with invitation-only access and a consumer service with open signup can have the same rule for signed-in users. Of 11 cases where that distinction mattered, eight had a signup flow visible in code. Three required configuration outside the repository.

Two of the 32 remaining holds were unclear. The reviewer did not independently clear every one of the 368 other repositories. Fewer warnings cannot establish that the apps got safer.

## Who was sampled?

The study sampled public TypeScript repositories matching Supabase across 30 dates between June and November 2026. The scanner recognized 351 as Supabase apps. AI authorship was not established. One reviewer read code without testing live services. Tuning on this sample limits generalization. A fresh holdout and manual checks of passing apps would help measure missed issues.

[Study notes and sampling limits](https://github.com/Meerkatia/guardmeerkat/blob/160813e43247ed7a5bf38e7e10877226613c5b43/benchmark/NOTES.md) · [Sample release review](/play/guardmeerkat/)
