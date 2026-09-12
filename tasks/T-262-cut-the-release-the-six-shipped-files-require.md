---
id: T-262
title: Cut the release the six shipped files require
type: deliverable
status: done
phase: review
parent: null
blocked_by: []
related: [T-231, T-182, T-247, T-257, T-258]
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-09-12
updated: 2026-09-12
adopter_visible: no
deliverables:
  - plugin/.claude-plugin/plugin.json
---

# T-262 — Cut the release the six shipped files require

## 1. Specify

**Outcome**
A tagged, published release whose manifest, tag message and release note agree, cut by
[`docs/PUBLISHING.md`](../docs/PUBLISHING.md), carrying the six files under `plugin/` that changed
after the `v0.6.0` tag.

**Why this one**
**The shipped tree moved and the manifest did not.** Six files under `plugin/` changed on 2026-08-23,
the day after the tag, and one of them is `cli.py`. §8 of the procedure states what that costs: a
bump exists because `claude plugin update` compares version strings, so a directory install whose
manifest never changes reports *already at the latest version* and keeps serving the snapshot it
copied.

**Measured on the maintainer's machine, 2026-09-12.** The user-scope install records
`gitCommitSha 174dff0`, three commits after the `v0.6.0` tag, and `git diff --stat v0.6.0 174dff0 --
plugin` is empty: none of those three touched the shipped subtree, so the installed copy **is** the
release. Forty commits later the repository had moved six shipped files ahead of it, under the same
version string, and nothing an adopter can read would say so.

**The authorization, and what it covers.**
[T-231](T-231-cut-the-next-release.md) §1 put tagging and publishing outside the unattended grant of
2026-08-22, on the ground that they are outward-facing acts and the owner's to make. The owner gave
the instruction directly on 2026-09-12, in session, in these words: *cut a v0.6.1 release with those
six files*. It covers this release and no other.

**Scope**
- In: the version bump, the procedure end to end, the tag, and the published release
- In: the release note, written to §7 before the humanizer, per §3
- Out: **the `v0.3.0` tag anomaly.** A tag exists with no GitHub release behind it. The owner raised
  it in the same message and the repair is destructive in one of its two readings, so it is a
  separate record and a separate answer
- Out: **the pre-release audit.** Not a step in the release procedure and never becomes one, which is
  the precedent T-231 set and the method document's own words
- Out: whether this plugin can be published in an Anthropic-run marketplace. The owner asked in the
  same message; it decides nothing about this cut

**Inputs**
- [`docs/PUBLISHING.md`](../docs/PUBLISHING.md) — §3's order, §5's gate, §6's pre-publish check,
  §7's release-note rule, §8's bump rule
- `plugin/.claude-plugin/plugin.json` — the manifest, and the only place the version is written

## 2. Plan

Seven steps, in the order §3 forces: the note is written to §7 **before** the humanizer, and the leak
check runs **after** any rewrite, because new text is what that check exists to read.

1. Establish the suite baseline on a clean tree, before the bump, so a later failure is attributable
2. Bump `version` to `0.6.1`, its single home
3. Run §7's rule over `v0.6.0..HEAD` and hold the three counts to the printed total
4. Draft the release note against that set
5. Run the `humanizer` skill over the note in file mode, with the maintainer's exception
6. Run §6's pre-publish check and the suite again, after the rewrite
7. Tag, push, publish

**Why the baseline is step 1.** The workflow's own header says four Windows failures are open and
invisible on Linux. A suite run after a change proves nothing about the change unless the same run
on the unchanged tree is on the record first.

## 3. Implement

**Step 1, the baseline.** Every module passed on Windows before anything was touched, which the
workflow header did not predict:

```
BASELINE failing modules:
```

**Step 2, the bump.** `"version": "0.6.0"` → `"version": "0.6.1"`, asserted unique before the write.
`git diff --stat` reports one file, one insertion, one deletion.

**Step 3, §7's rule over `v0.6.0..HEAD`.** Four closed tasks ship, and the three counts sum to the
printed total:

```
no T-250
yes T-247
yes T-257
yes T-258

total    4
yes      3
no       1
UNMARKED 0
```

`UNMARKED` is zero, so the note is not blocked. The three `yes` rows are what it must describe or
waive; [T-250](T-250-give-the-context-registers-the-permitted-shape-for-history.md) is marked `no`
and is waived by its own judgement, made at the time the work was understood rather than now.

**Step 6, the gates.** §6's pre-publish check prints the accepted block and nothing else:

```
tasks/T-085-install-the-published-plugin-on-a-machine-that-has-never-seen-it.md:123
tasks/T-085-install-the-published-plugin-on-a-machine-that-has-never-seen-it.md:144
```

Two lines, one file, matching §6's accepted counts exactly. `claude plugin validate .` passes with
the standing `author` warning, unchanged by this cut.

**What changed**
- `plugin/.claude-plugin/plugin.json` — `version`, and nothing else in the file

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The manifest, the tag and the release note agree on one version | met | `0.6.1` in all three, the manifest being its only written home. |
| §7's rule was run over what the release ships, and `UNMARKED` is zero | met | Four tasks, `3 + 1 + 0 = 4`. The sum is the evidence that nothing was skipped, not the zero. |
| Every `adopter_visible: yes` task is described in the note or consciously waived | met | T-247, T-257 and T-258 are each described. T-250 is marked `no` and is waived on that mark. |
| §6's pre-publish check prints the accepted set and nothing else | met | Two lines, both in T-085, matching the counts §6 records. |
| The note opens without claiming to cover a milestone | met | §7's rule on the opening sentence. It describes a selection and says so. |
| The suite was green before the bump as well as after | met | The baseline is in §3 and is the reason the second run means anything. |

**Adopter-visible?** no — a release is how other work reaches an adopter, not a change in its own
right. The version string is the one thing an adopter reads, and §8 already governs why it moved.
`adopter_visible: no` set at `specify`, unchanged.

**Child fix tasks raised**
- none.

**What this record does not settle.** The `v0.3.0` tag and the Anthropic-marketplace question both
arrived in the same instruction and are both out of scope above. Neither is closed by this release.

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-09-12 | → done | **Written during the cut rather than before it**, which is the honest order and not the one T-231 modelled. The owner's instruction arrived as a direct request in a session already holding the measurement that justified it, so the record carries the evidence it was built from rather than a plan it was checked against. The baseline run is the part that would have been lost: it is worth nothing after the change and cannot be reconstructed. |
