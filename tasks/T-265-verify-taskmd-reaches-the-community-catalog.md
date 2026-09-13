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
updated: 2026-09-13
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
- The Console submissions page, `https://platform.claude.com/plugins/submit`: the only place a review
  outcome is visible. It is behind the owner's sign-in, so a session cannot read it

**Checked 2026-09-13, on the owner's request: absent, and the catalog cannot yet say why.**

No entry on the catalog's `main` is named `taskmd`, and no entry mentions `uchimata2` anywhere in its
text, so a listing under a different name would also have shown. `sync/batch-plus-197`, a sync branch
last committed 2026-04-08, gives the same result. The other branches were not searched: the newest
`add-community-batch-*` is dated 2026-07-27, before there was anything to find. No pull request or
issue in the catalog repository mentions `taskmd` or `uchimata2`.

**The absence carries no information about the review, because the catalog stopped moving before
the submission.** Anthropic's documentation says the public catalog syncs nightly. The repository
shows otherwise:

```
main, last commit                 2026-08-24  a727be1  bump(qodo) (#2373)
newest add-community-batch-*      2026-07-27
sync/batch-plus-197, last commit  2026-04-08
last merged pull request          #2373, 2026-08-24; #2375, #2379, #2380 closed unmerged; #2377 open
catalog file                      2,282 entries, 1,565,989 bytes, identical to the 2026-09-12 copy
```

The submission was made on 2026-09-12, nineteen days after the last change. **An entry missing from a
catalog that has not changed since before the submission means the check did not look, not that the
plugin was refused.** Two consequences for whoever runs this next:

- **The reasonable wait in the scope above starts when the catalog next changes, not at submission.**
  Read `main`'s last commit date first. While it predates 2026-09-12, the search answers nothing
- **Until then only the owner can read the outcome**, on the Console page listed under Inputs

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-09-13 | no change | Checked on the owner's request and recorded in §1. **Absent, and the absence is not a result**: the catalog's last change predates the submission by nineteen days, so the search could not have found an entry whatever the review decided. Left `proposed`, because nothing here can advance until the catalog moves or the owner reads the Console. |
| 2026-09-12 | → proposed | Raised at T-264's close rather than named inside it. **A residual flagged for the owner inside a closing record dies at close**, because sweeps read open work. Deliberately left `proposed`: there is nothing to check until the review runs. |
