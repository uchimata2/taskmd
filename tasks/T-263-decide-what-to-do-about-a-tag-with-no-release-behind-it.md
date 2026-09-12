---
id: T-263
title: Decide what to do about a tag with no release behind it
type: decision
status: done
phase: review
parent: null
blocked_by: []
related: [T-133, T-183, T-262]
work_package: M7
owner: the project owner
business_value: low
effort: xs
created: 2026-09-12
updated: 2026-09-12
adopter_visible: no
deliverables: []
---

# T-263 — Decide what to do about a tag with no release behind it

## 1. Specify

**Outcome**
A recorded answer on the `v0.3.0` tag, so the next person who counts the tags against the releases
meets the decision rather than the gap.

**Why this one**
**Six tags, five releases.** `v0.3.0` is an annotated tag on `ee98040`, dated 2026-08-11, pushed to
origin, carrying `v0.3.0` as its whole message. No GitHub release stands behind it. Found on
2026-09-12 while reading the release list for [T-262](T-262-cut-the-release-the-six-shipped-files-require.md),
which is the only reason it surfaced at all: nothing looks for it.

**It was a real version, not a stray tag.** `plugin.json` reads `0.3.0` at that commit. `v0.4.0`
landed hours later on the same day, under *Ship the v0.2 work as 0.4.0*, so the number was spent and
then overtaken inside one afternoon.

## 2. Plan

Three options, priced, and the question put to the owner with the recommendation named.

## 3. Implement

**The owner's answer, 2026-09-12: leave the tag and record the decision.**

**What it rejected, and why each was worse:**

- **Delete the tag on origin and locally.** The only option that removes the anomaly, and the only
  one that destroys something. Any clone or install pinned to `v0.3.0` breaks, and it rewrites a
  dated public record. [T-133](T-133-decide-what-to-do-about-a-published-release-note-that-breaks-the-rule.md)
  refused exactly that for a published release note, and
  [T-183](T-183-decide-what-to-do-about-a-machine-block-already-published-in-t-085.md) refused it for
  a published machine block. A third case deciding the other way would leave the project with no rule.
- **Publish the missing release page.** Nothing is destroyed and the counts agree afterwards. It was
  rejected as manufacturing an announcement for a version nobody announced, which is a different
  falsehood from the gap it repairs.

**Why the gap is tolerable.** A missing release page is visibly absent. Both alternatives replace
something absent with something present and wrong, which is the harder failure to notice later.

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The answer is recorded where someone counting tags against releases will find it | met | This record, related from T-262, which is where the count was taken. |
| The rejected options are recorded beside the decision, not only the chosen one | met | Both, with what each costs. |
| Nothing published was changed | met | The tag, its commit and the five release pages are untouched. |

**Adopter-visible?** no — nothing an install copies changes, and no published page moves.

**Child fix tasks raised**
- none.

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-09-12 | → done | Raised and answered in one session. **The owner's instruction was *clean up the 0.3.0 tag*, which has two opposite readings**, and the destructive one was the plainer of the two. It was put back as a question rather than assumed, because deleting a pushed tag cannot be undone from here. The answer was the conservative reading. |
