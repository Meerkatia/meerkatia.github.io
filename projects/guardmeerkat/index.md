---
layout: project
project: guardmeerkat
image: /assets/launch/social/guardmeerkat.png
lang: en
alt: /ko/projects/guardmeerkat/
title: "guardmeerkat · App and skill security reviews"
description: "Review app code and agent skills for exposed secrets and access issues. The agent checks scanner findings against the code and suggests fixes. Confirm deployment settings separately when the repository lacks that information."
---

## First review

After installation, open a new thread in your app folder and ask “Is my app safe to launch?” The agent checks scanner leads against the code and points to the files and lines behind each launch blocker.

![Guardmeerkat reviewing a sample app and reporting results](/assets/guardmeerkat/demo.gif)

## Read the verdict

For **NO-GO**, address the findings and repeat the review with the same scope. **GO** means the review found no launch blockers in scope. Check deployment settings and user permissions separately.

To review a downloaded skill before installation, point to its folder and ask “Is this skill safe to install?”
