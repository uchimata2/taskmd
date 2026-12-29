---
id: T-265
title: Publish taskmd in Anthropic's directory, and check that it installs from there
type: admin
status: done
phase: review
parent: null
blocked_by: []
related: [T-264, T-253, T-085, T-271, T-269]
work_package: M7
owner: the project owner
business_value: low
effort: xs
created: 2026-09-12
updated: 2026-12-29
adopter_visible: no
deliverables: []
---

# T-265 — Publish taskmd in Anthropic's directory, and check that it installs from there

## 1. Specify

**Outcome**
taskmd is published in Anthropic's plugin directory and installs from there, or the owner has decided not to
publish it, with the reason.

**It is not published, by the owner's decision of 2026-12-29**, and people install taskmd from GitHub, as the README says. The reason
is in section 3. What follows was so before that.

**Where it stood, from the owner's submissions page, `https://claude.ai/directory/manage`, on 2026-12-28.** taskmd passed its checks and is *Ready to publish*:
*Publish when you're ready.* It is not live, and the next step is the owner's.

**This task looked in the wrong place until 2026-12-28.** A published plugin appears in the directory that
claude.ai, the apps and Cowork share, and reaches Claude Code through account sync as `<name>@synced`
([submission status](https://claude.com/docs/directory/submission-status.md),
[publishing](https://code.claude.com/docs/en/plugins/publish.md)). The repository
`anthropics/claude-plugins-community` is not that directory: two other plugins of this owner are published and
neither is in it. So the absences recorded below say nothing about taskmd.

**What publishing commits to.** Later versions that pass go live by themselves unless auto-publish is off
([submitting](https://claude.com/docs/plugins/submit.md)), and a new commit on the tracked branch is a new version.
Whether *Ready to publish* expires is not stated.

**Acceptance criteria**
- [x] The owner has published it, or has decided not to and the reason is here
- [ ] If published: which branch or tag the directory tracks, and whether auto-publish is on, are recorded
- [ ] If published: the entry's text is read where a user meets it, and one install from there runs `check`

**Open questions**
- none. Both that stood here, which version to publish and which one the page has ready, are answered in section 3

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
- The owner's submissions page, `https://claude.ai/directory/manage`: the only place a review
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

## 2. Plan

None was written. The first look at the page decided the task.

## 3. Implement

**What the owner's submissions page said on 2026-12-29**

| Version | Security scan | Directory policy | Can it go live |
| :--- | :--- | :--- | :--- |
| 1.0.0, `ccae681` | passed | refused | no |
| 0.7.0, `37995b0` | passed | refused | no |
| 0.6.1, `c0d658a` | passed | a reviewer waived the rule for this version, on 2026-10-03 | yes, by a click of the owner |

**The rule**, for 0.7.0 and 1.0.0 alike: the directory takes programs, scripts and anything in a `bin/` folder only from a *Verified organization*.
What it takes from others is Markdown, text, JSON, YAML and images. taskmd is a Python program with launchers: 11 of the 29 files that
1.0.0 installs are of the refused kinds. Without them nothing is left that builds an index or checks one.

**Verified** means, in the words of the page, that *your organization is a real company*. It takes a paid plan, a domain that is proven, and a
person at Anthropic who compares the legal name and the website with it. No page read here says that a private person cannot ask, and none
describes how one would pass.

**Decisions & assumptions**
- **taskmd stays on GitHub and is not published in the directory.** The owner's words: *I just wanted to offer my tool to the public, but if this
  is not the way to do that, I don't mind. I keep it updated in GitHub only, that's fine for me.* 2026-12-29
- Rejected: **publish 0.6.1.** It has the serious faults that 1.0.0 corrects, and since every later version is refused, whoever installs it from
  there stays on it.
- Rejected: **appeal the refusal of 1.0.0.** One appeal is possible for each decision, so each later version would need its own. The rule
  names what it refuses and taskmd is that, so there is no mistake to point at.
- Rejected: **take the programs out.** What is left would be a method without its tool.
- **The submission stays as it is.** It costs nothing, and each release is scanned there. Its *Publish* button is for 0.6.1.

**What would open this again**: the directory takes scripts from everybody, or the owner has a verified organization.

**Outputs produced**
- none. The decision is the outcome

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The owner has published it, or has decided not to and the reason is here | met | Decided not to. Section 3 |
| If published: which branch or tag the directory tracks, and whether auto-publish is on, are recorded | does not apply | Not published. The page follows the default branch, `master`, and auto-publish is on, which does not hold for a first version |
| If published: the entry's text is read where a user meets it, and one install from there runs `check` | does not apply | There is no entry |

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-09-13 | no change | Checked on the owner's request and recorded in §1. **Absent, and the absence is not a result**: the catalog's last change predates the submission by nineteen days, so the search could not have found an entry whatever the review decided. Left `proposed`, because nothing here can advance until the catalog moves or the owner reads the Console. |
| 2026-09-12 | → proposed | Raised at T-264's close rather than named inside it. **A residual flagged for the owner inside a closing record dies at close**, because sweeps read open work. Deliberately left `proposed`: there is nothing to check until the review runs. |
| 2026-12-28 | no change | Checked again by [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 8. Still absent among 2,272 entries. The catalog has moved since the submission, on 2026-11-23 and 2026-12-16, so the absence now says something. Only the owner can read the review's outcome, in the Console. |
| 2026-12-28 | no change | To be cancelled once the owner has read the review's outcome in the Console, agreed by the owner on 2026-12-28, on the list of [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 8. Nothing here can advance before that |
| 2026-12-28 | no change | **The two rows above rest on the wrong catalog.** The owner showed their submissions page, `https://claude.ai/directory/manage`: taskmd passed and is ready to publish. The outcome is rewritten in §1, and the agreement to cancel falls away, because it assumed the plugin had not been accepted. |
| 2026-12-28 | no change | 0.7.0 was released on this day ([T-278](T-278-release-0-7-0.md)), so the question whether to wait for [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md) is answered. The open question is written again in section 1. |
| 2026-12-29 | no change | **1.0.0 is released**, by [T-246](T-246-cut-1-0-0-once-the-audit-s-findings-are-applied.md), so the release that section 1 recommends to wait for is there. All three problems it names are corrected in it. What is left is the owner's: see which version the submissions page has ready, and publish or decide not to. |
| 2026-12-29 | → in_progress | **The owner asked for the task**: *Let's do T-265, the Anthropic directory*, and opened the submissions page for this session to read. Nothing on it was changed. |
| 2026-12-29 | in_progress → done | Not published, by the owner's decision, after 1.0.0 was refused like 0.7.0. |
