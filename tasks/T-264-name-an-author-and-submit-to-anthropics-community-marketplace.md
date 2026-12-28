---
id: T-264
title: Name an author and submit to Anthropic's community marketplace
type: deliverable
status: done
phase: review
parent: null
blocked_by: []
related: [T-262, T-085, T-067, T-265]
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

**What the form asked, recorded because nothing else holds it.** Two screens. The first takes the
repository link, an optional **path within the repository**, a homepage, the plugin name, a
description and example use cases. The second takes supported surfaces (Claude Code, Claude Cowork),
an optional licence and privacy-policy URL, and a contact address.

- **The path field is the one that can go wrong silently.** This repository's root holds a
  *marketplace* manifest; the *plugin* manifest is under `plugin/`. Left blank the field means the
  repository root, which is not a plugin. `plugin` was entered.
- **Claude Code only.** The field's own instruction is to test each surface first. Cowork has never
  been run here, and the plugin ships a `bin/` entry point and a Python CLI, which is exactly what
  differs between surfaces.
- **No privacy-policy URL**, because there is nothing to describe. No network import appears anywhere
  under `plugin/`, and the only subprocess is `git`.

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The manifest names an author | met | The public account the repository is published under. No new identity introduced. |
| `claude plugin validate --strict` exits 0 | met | `✔ Validation passed`, rc=0. The same check the review pipeline runs. |
| Submitted to the marketplace that accepts submissions | met | The Console form, 2026-09-12, by the owner. Not the official marketplace, which takes none. |
| The three gates stayed green across the change | met | `check` rc=0, no failing test module, pre-publish check at its accepted two lines. |

**Adopter-visible?** no — `author` is directory metadata. Nothing an install does changes, which is
also why no version was spent.

**Child fix tasks raised**
- [T-265](T-265-verify-taskmd-reaches-the-community-catalog.md), for the half this record cannot
  reach: approval is Anthropic's and the catalog syncs nightly, so nothing here proves the entry
  exists. A residual named only in a closed record dies with it.

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-09-12 | in_progress → done | Submitted by the owner. **The record carries a correction to an answer already given in session**: that the official marketplace accepts submissions. It does not, and the marketplace README's own wording is what produced the error, which is why the correction names both sources. |
| 2026-09-12 | → in_progress | Field added and all three gates green. **Held open deliberately**: the submission is a sign-in-gated form, and closing this record would take the residual with it. |
| 2026-12-28 | no change | The Console form submits to Anthropic's plugin directory, not to the `claude-plugins-community` catalog this record names. [T-265](T-265-verify-taskmd-reaches-the-community-catalog.md) carries the correction and the publishing. |
