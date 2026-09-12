---
id: T-265
title: Verify taskmd reaches the community catalog
type: admin
status: proposed
phase: specify
parent: null
blocked_by: []
related: [T-264, T-253, T-085]
work_package: M7
owner: the project owner
business_value: low
effort: xs
created: 2026-09-12
updated: 2026-09-12
adopter_visible: no
deliverables: []
---

# T-265 — Verify taskmd reaches the community catalog

## 1. Specify

**Outcome**
Evidence that the submitted entry exists and installs, or a recorded answer that it was not accepted.

**Why this one**
[T-264](T-264-name-an-author-and-submit-to-anthropics-community-marketplace.md) ends at *submitted*,
which is the last fact a session here can establish. Approval is Anthropic's, and their documentation
says the public catalog syncs nightly from the review pipeline, so there is a gap between an approval
and an installable entry. Nothing in this repository would notice either outcome.

**This project has been here before.** `0.4.0` shipped with nothing checking it from outside, and
[T-085](T-085-install-the-published-plugin-on-a-machine-that-has-never-seen-it.md) exists because a
release is not the last step of a release. A directory listing is the same shape: the submission is
the act, and the entry is the thing that has to be true.

**Scope**
- In: whether `taskmd` appears in `anthropics/claude-plugins-community`'s `marketplace.json`
- In: **what the entry says**, since the catalog stores its own description rather than reading the
  manifest, so a wrong or truncated one is invisible from here
- In: one install from `@claude-community` on a machine that has never seen the plugin, or a recorded
  reason that is not reachable. [T-253](T-253-exercise-the-plugin-install-route-against-a-published-release.md)
  carries the same question for the release route and should be read first
- Out: chasing a rejection. If the entry is absent after a reasonable wait, record the absence and
  what was checked; a review outcome is not this project's to decide

**Inputs**
- `https://github.com/anthropics/claude-plugins-community/blob/main/.claude-plugin/marketplace.json`
  — the catalog, searchable for the name
- The submitted values, recorded in T-264 §3

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-09-12 | → proposed | Raised at T-264's close rather than named inside it. **A residual flagged for the owner inside a closing record dies at close**, because sweeps read open work. Deliberately left `proposed`: there is nothing to check until the review runs. |
