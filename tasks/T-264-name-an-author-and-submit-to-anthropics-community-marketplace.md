---
id: T-264
title: Name an author and submit to Anthropic's community marketplace
type: deliverable
status: in_progress
phase: implement
parent: null
blocked_by: []
related: [T-262, T-085, T-067]
work_package: M7
owner: the project owner
business_value: medium
effort: s
created: 2026-09-12
updated: 2026-09-12
adopter_visible: no
deliverables:
  - plugin/.claude-plugin/plugin.json
---

# T-264 — Name an author and submit to Anthropic's community marketplace

## 1. Specify

**Outcome**
The manifest names an author, `claude plugin validate --strict` exits 0, and taskmd is submitted to
the marketplace Anthropic actually accepts submissions for.

**Why this one**
The owner asked for both on 2026-09-12. `author` was the only warning
`claude plugin validate` raised, and it is the field every entry in Anthropic's directory carries.

## 2. Plan

Add the field, re-run the three gates, then submit.

## 3. Implement

**The field.** `"author": {"name": "uchimata2", "url": "https://github.com/uchimata2"}`, taking the
public account the repository is published under rather than introducing any new identity. The
validator accepts `url`, which is not in the documented minimal example.

```
$ claude plugin validate . --strict
✔ Validation passed                                     rc=0
```

Before the field, the same command raised one warning; `--strict` treats a warning as an error, and
the review pipeline runs this check on every submission.

**No version bump.** The field changes nothing an install does, and §8 of
[`docs/PUBLISHING.md`](../docs/PUBLISHING.md) spends a bump per batch rather than per fix. The
community catalog pins a **commit SHA** and its CI moves the pin as commits land, so the directory
does not read the version at all.

**The submission target was wrong, and the correction is the substance of this record.**

- **`claude-plugins-official` takes no submissions.** Anthropic's own documentation, read
  2026-09-12: it is curated at Anthropic's discretion, *there is no application process*, and the
  submission form does not add plugins to it. The marketplace README's *third-party partners can
  submit plugins for inclusion* reads the other way, which is what produced the wrong answer.
- **`claude-community` is the one that accepts submissions**, published as
  `anthropics/claude-plugins-community` and added by a user as `@claude-community`.
- **Two forms, and only one is open to an individual.** The claude.ai form needs a Team or
  Enterprise organization with directory-management access. The Console form at
  `platform.claude.com/plugins/submit` is the route for an individual author.

**Where it stopped.** The Console form is behind a sign-in. A session here cannot authenticate, so
the submission is the owner's to make. Everything the form validates is ready and green.

## 4. Review

Not started. The remaining step is the owner's.

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-09-12 | → in_progress | Field added and all three gates green. **Held open deliberately**: the submission is a sign-in-gated form, and closing this record would take the residual with it. The record also carries a correction to an answer already given in session, that the official marketplace accepts submissions. It does not. |
