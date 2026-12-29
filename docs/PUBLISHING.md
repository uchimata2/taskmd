# Publishing — what has to be true of text a stranger reads

Read this when publishing anything, or when writing something that will be published. It is **not**
always-loaded: `../CLAUDE.md` carries a one-line pointer to it, because this rule binds at
publication rather than on every turn, and a rule paid for on every turn of every session is a rule
charged for a moment that happens rarely. Decided in
[T-079](../tasks/T-079-humanize-the-human-facing-documents-before-publishing.md).

**The pre-publish leak check now lives here too** (§6), moved out of `../CLAUDE.md` by
[T-047](../tasks/T-047-move-the-conduct-rules-that-bind-before-task-work-into-tier-1.md) for the same
reason this file exists: it binds at publication, and a rule paid for on every turn is charged for a
moment that happens rarely. It was the single largest block in tier 1, for something needed once.
`../CLAUDE.md` keeps the constraints themselves — what may not be written down — and points here for
the check that enforces them.

---

## 1. What is covered

**The test: text a stranger reads before they have installed anything.** That is the rule. It is
deliberately not a list of files — a list goes stale the first time a document is added, and it goes
stale silently, which this project has already paid for once in `.handoff/config.md`'s
`reconcile_targets`.

Applying the test today gives `README.md`, the pages it sends a newcomer to (`docs/INSTALL.md`, `docs/MESSAGES.md`, `examples/`), what
GitHub shows beside it (`CONTRIBUTING.md`, `SECURITY.md`, the forms in `.github/`, the repository description), the plugin manifest's
`description` and the marketplace manifest's `metadata.description`. A document written next month
is covered or not by the same test, with nothing here to edit.

**A tag message and its GitHub release are covered, and nothing enforces it.** The maintainer's
answer, 2026-08-11
([T-127](../tasks/T-127-decide-whether-a-release-note-is-text-a-stranger-reads.md)). A release page is
the second thing someone evaluating the plugin opens after the README, so §1's test catches it on the
literal reading; the rival was excluding it on the same grounds as a commit message, which keeps the
covered set to things a script can read and loses the reader the test is about. A stated rule nobody
enforces beats an unwritten one.

**One published page breaks this rule and is deliberately left alone.** `v0.2.0`'s release body
carries four em dashes; every other release body and all four tag messages are clean. The
maintainer's answer, 2026-08-11
([T-133](../tasks/T-133-decide-what-to-do-about-a-published-release-note-that-breaks-the-rule.md)):
the page was written before the rule was adopted, and rewriting a dated public record after the fact
is the act METHOD rule 5 forbids for a task record. Named here rather than left as a contradiction
somebody re-files.

**Write both of them to a file and pass the file, never through a shell.** `v0.4.0`'s published body
carries `adopter` followed by a backtick where an apostrophe belongs, because the text crossed a
PowerShell here-string on its way to the tag. It is the same hazard §6 states for the leak-check
fixture, arriving in the one text nobody validates: the note is covered prose and no gate reads it,
so a transit artifact lands on the release page and stays there. Compose the note with something that
never puts it on a command line, then `git tag -F` and `gh release --notes-file` it. In the file for the
release page each paragraph is one line, because GitHub shows a line break wherever that text has one.

**Two texts, not one, and only one of them is even reachable.** The annotated tag message and the
GitHub release body are separate: measured on 2026-08-11, `v0.2.0`'s tag message is 936 characters
and its release body 2591, and they say different things. A tag message can at least be listed with
`git for-each-ref`; a release body lives on GitHub and needs the network, which this project's
dependency-free and offline constraints put out of the suite's reach. So the §5 gate reaches neither —
its pathspec lists files, and neither of these is a file — and **both are written by eye, to the same
rule as the README.** That is the residue §5 names, arriving for the first time with a name.

**What is excluded, and why** — the maintainer's reason, 2026-08-09: *keep them efficient for AI
parsing.*

- **Commit messages.** Read by people, but after they have arrived, and they are the audit trail.
- **The plugin's agent-facing instructions** — `plugin/skills/`, `plugin/skills/taskmd/docs/`, the schema config.
  The compression that reads as machine-written is the feature there, and `SKILL.md`'s `description`
  is served to every session unasked, where characters are the budget.
- **Task files.** An audit trail of work already done. Rewriting their prose edits the history
  rather than the product.
- **This document**, by its own test: nobody reads it before installing. It is written in the house
  style, em dashes included, and that is not an oversight.

## 2. How

**How such a text is written and tested is in [`WRITING.md`](WRITING.md).** This section is its fourth step.

Run the `humanizer` skill (`humanizer@humanizer`, from the `blader/humanizer` marketplace) over the
covered text in its **file mode**, which rewrites in place and leaves code blocks, front-matter and
link targets alone.

**The exception, from the maintainer, verbatim:**

> When humanizing docs: preserve tables, code blocks, heading hierarchy, and **Label:** value
> bullets. Skip patterns 15, 16, 18. Apply the rest.

The three skipped patterns are numbered sections of the skill, and they are **named here as well as
numbered**, because a bare number pointing into a third-party document breaks silently when that
document is renumbered. In version 2.9.1 they are **15 Overuse of Boldface**, **16 Inline-Header
Vertical Lists** and **18 Emojis**. Each is load-bearing in a technical document: this project
carries its decisions in bolded labels and its rules in inline-header lists, so stripping them would
flatten the structure that makes a document skimmable rather than remove a tell.

**Two escapes in the skill are deliberately not taken.** Both would let this project keep its em
dashes, and the maintainer's answer on 2026-08-09 was to apply pattern 14 and cut them:

1. *Voice Calibration* says a supplied writing sample outranks §14, so handing over this tree's
   existing prose as a sample would preserve them at their current frequency.
2. *Detection guidance* lists "em dashes alone" under what not to flag.

Anyone reading the skill will find both. They are foreclosed for covered text, not overlooked.

## 3. Order

The leak check in `../CLAUDE.md` runs **after** any rewrite, never before. A rewrite is new text, and
new text is exactly what that check exists to read.

**The release note is written to §7 before it is written to the humanizer.** What it must not omit is
derived from what the release ships, so the coverage question is settled while the note is still a
draft rather than after it has been styled.

## 4. Where the repository description lives

**`repo-description.txt`, beside this file.** Its entire content is the value, which is why it is not
Markdown: nothing in it is prose about the description, so there is nothing to strip before using it.
It is set on the repository at publication
([T-006](../tasks/T-006-package-document-and-publish.md) §2 step 7).

It moved here from
[T-079](../tasks/T-079-humanize-the-human-facing-documents-before-publishing.md) §3, which still
holds the before and the audit that produced the text and is the reason it reads as it does. A task
record was the wrong home for a value the gate below has to read: task files are excluded from this
rule, so a gate would have had to scan what the rule exempts (T-081).

## 4a. The plugin's name is written twice, and what forces it

`taskmd` is the value of `name` in **both** `.claude-plugin/marketplace.json` (at `plugins[0].name`)
and `plugin/.claude-plugin/plugin.json`. One fact, two homes — which
[`METHOD.md`](../plugin/skills/taskmd/docs/METHOD.md) §4 permits only where the single write was
**attempted and refused**. It was, on 2026-08-22, in both directions:

```text
$ claude plugin validate .          # with plugins[0].name deleted
  ❯ plugins.0.name: Invalid input: expected string, received undefined
✘ Validation failed                                                    exit 1

$ claude plugin validate .          # with plugin.json's name deleted
  ❯ plugins[0] plugin.json → name: Invalid input: expected string, received undefined
✘ Validation failed                                                    exit 1

$ claude plugin validate .          # both restored
✔ Validation passed with warnings                                      exit 0
```

**Both manifests require it, so neither copy can go.** The day one of them stops requiring it, delete
that copy and this section.

**This is written here rather than beside either copy because JSON carries no comment**, and the one
place that could hold it answers with a standing complaint:

```text
$ claude plugin validate .          # with an explanatory key added to plugins[0]
  ❯ plugins[0]._why_name_is_here: Unknown field '_why_name_is_here'. Claude Code ignores it at
    load time.
```

An explanation that makes every future run of the gate print a warning is worse than one a directory
away, so the constraint lives in the document that governs the manifests — which is the nearest a
reader gets to meeting it. Recorded by
[T-207](../tasks/T-207-test-the-platform-claims-this-repository-s-own-second-copies-rest-on.md).

## 5. The gate

Run before publishing, and before any redeployment. It must print a file count and **nothing else**.

```bash
( cd "$(git rev-parse --show-toplevel)" && set -- $(git ls-files --cached --others --exclude-standard 'README.md' 'CONTRIBUTING.md' 'SECURITY.md' 'docs/INSTALL.md' 'docs/MESSAGES.md' 'docs/repo-description.txt' 'examples/*.md' '.github/*.md' '.github/ISSUE_TEMPLATE/*' '.claude-plugin/*.json' '*/.claude-plugin/*.json') && { [ "$#" -gt 0 ] || { echo "covers 0 files - the pathspec is wrong"; exit 2; }; } && echo "$# file(s) covered" && grep -nI -e '—' -e '–' "$@" )
```

Three outcomes, deliberately distinguishable:

| Exit | Means |
| :---: | :--- |
| 1 | Clean. The count printed, no lines after it |
| 0 | Violations. Every line is a covered document carrying an em or en dash |
| 2 | **The gate is broken**, not the tree. It resolved to no files at all |

**The suite runs this rule too, and reads it from here.** `tests/test_publishing.py` lifts the
pathspec and the two characters out of the command above rather than restating them, so a covered
document added to that line arms the test with nothing edited anywhere else — and a shape the test
cannot parse is a failure, not a skip. It exists because this gate was red for two releases and
nobody had disobeyed it; nobody had run it
([T-126](../tasks/T-126-catch-dash-gate-drift-before-publication-rather-than-at-it.md)). The command
here stays, because a person publishing wants to see the lines rather than a test name, and because
it is the rule's one home.

**Read the count, not just the silence.** A run that reports zero files and prints nothing else is
the failure mode this project has hit three times now — T-034, T-080, and the reason exit 2 exists
here. The count is why the pathspec cannot rot quietly.

The `cd` is load-bearing for the same reason it is in the leak check: `git ls-files` lists the
subtree you are standing in, so an unanchored gate run from `plugin/` would cover a smaller set and
say so only in a number nobody was reading (T-080).

### What passing does **not** prove

It does not prove a document was humanized. Pattern 14 is the only part of §2 a script can judge, so
the gate is a **proxy**: failing it proves the rewrite did not happen, and passing it proves only
that one pattern is absent. The rewrite is a judgement and needs the skill and an agent. Treating a
green gate as evidence of a humanized document is the mistake `../CLAUDE.md` warns about for
validators generally, and it is written here because this gate is the one most likely to invite it.

### What it covers, and the one thing it cannot derive

The pathspec covers the README and the pages named in §1, the description above, and **every** plugin or marketplace manifest
anywhere in the tree, so a second manifest is gated the day it is added, with nothing edited. What it
cannot do is notice a covered document of a **new kind** — a `CONTRIBUTING.md`, a landing page. The
test in §1 still governs that, and adding one pattern to the line above is the whole of the work.
That residue is stated rather than hidden, because a gate believed to be exhaustive is worse than one
known to be partial.

**One covered text is now known to be beyond it, by name**: the tag message and the GitHub release
body, neither of which is a file. §1 says so and says nothing enforces them.

---

## 6. The pre-publish check

**A push to `master` reaches everybody who installs or updates**: see §8 before you make one.

**`python tools/run_tests.py` runs every test, several at once**, and names each one that failed, was skipped or never ran.
On Windows, put Git's `bin` folder on the path first. The tests of §5 to §7 need `sh`, and where it is not found, as in
PowerShell, they are skipped.

Run over every file a push would send. **It must print exactly the accepted set listed below, and
nothing else.** Every other hit is either a leak or a label that needs adding to
`control/LOCAL-CONTEXT.md`.

```bash
( cd "$(git rev-parse --show-toplevel)" && git ls-files -z --cached --others --exclude-standard ':!tests/fixtures/leak-check/' | xargs -0 grep -nIE '\b[A-Za-z]:[\\/][A-Za-z0-9._-]+[\\/]|/(home|Users)/|[\\]{2}[A-Za-z0-9._-]+[\\]|[0-9]{1,3}(\.[0-9]{1,3}){3}' )
```

Four classes: Windows drive paths, home directories, UNC paths, IP addresses. `git ls-files` is what
makes it meaningful, but **only with those three flags**: on its own it lists what git already
*tracks*, which silently omits every file the session just created. `--cached --others
--exclude-standard` is tracked files **plus** untracked-but-not-ignored ones — so it sees exactly
what a push would send, and anything gitignored is still out of scope by construction. Do not
shorten it to `-co`: the point of the line is that a reader can see what it covers. The omission was
silent for as long as it existed — a check that reads none of the files it was aimed at prints
nothing, which is also what success looks like ([T-034](../tasks/T-034-let-the-pre-publish-check-see-files-not-yet-tracked.md),
which measured it and proved the fix by making it catch a leak in an untracked file).

**The two accepted lines, and why the pass condition is a count.**
[T-085](../tasks/T-085-install-the-published-plugin-on-a-machine-that-has-never-seen-it.md) §3 records
what a clean test machine looked like, and two of its lines carry a home directory built from the
maintainer's user name, beside an OS version. **The maintainer decided on 2026-08-18 to leave it**:
the name is one character off the public account this repository is published under, the block has
been public since the task closed, and both alternatives are worse — editing the record leaves the
text in git history while damaging an audit trail, and rewriting history breaks every clone for a
disclosure already made. The decision and its rejected options are in
[T-183](../tasks/T-183-decide-what-to-do-about-a-machine-block-already-published-in-t-085.md).

**It is not excluded by pathspec, and that is the point.** An exclusion would blind the check to
whatever that file gained afterwards, and the exclusion below is one pathspec rather than a second
contract. So T-085 is still scanned and still prints. What it may print is this, and only this:

```text
# accepted  <path>  <lines>
tasks/T-085-install-the-published-plugin-on-a-machine-that-has-never-seen-it.md  2
```

**That block is the whole of what a passing run may contain.** A hit in a file it does not name is a
finding; so is a different number of hits in a file it does name — which is what keeps T-085 scanned
rather than silenced, and what would catch anything that file gained later. The counts are here and
nowhere else, so changing what is accepted is one edit.

Read the set, not the silence — the same rule §5 states for its own gate, and for the same reason: a
check whose expected output is "some noise" stops being read, which is exactly how the accepted block
sat in this output unnoticed for days. `tests/test_publishing.py` reads this block and holds it on
every run, so the gate is no longer only as good as somebody remembering to type it
([T-186](../tasks/T-186-run-the-leak-check-in-the-suite-not-only-at-publication.md)).

**The `cd` is not decoration.** `ls-files` lists the subtree you are standing in, and the exclusion
is a pathspec resolved against the same place — so run from a subdirectory the unanchored command
read a quarter of the tree *and* printed its own fixture as five leaks. Both halves are invisible:
the alarm hides the under-scan, and anchoring only the exclusion silences the alarm while leaving the
blindness (T-080, which measured both and rejected that smaller fix for exactly this reason). Judge a
run by the file count, not by its silence.

**Run it last, after the task record is written — not before.** The check reads files, so it cannot
see one that does not exist yet, and the text most likely to trip it is the write-up of a task
*about* the check: quoting a matched line into a task record re-creates the leak. This has now
happened twice, in T-013 and again in T-018 while fixing T-013. Describe the result and point at the
fixture; never paste the lines.

**The excluded path is the check's own fixture, and dropping the exclusion is how the check is
proven.** `tests/fixtures/leak-check/samples.txt` holds deliberately-fabricated lines, and each says of
itself whether it `must be caught` or `must be ignored`. Every class has at least one of the first kind. So there are two runs of one
command — with the exclusion, the tree must print **the two accepted lines above and nothing else**;
without it, **those two plus every line the fixture marks `must be caught`, and nothing else**. The second run is what a clean tree can never prove
on its own, and keeping it in the same command is what stops the proof drifting from the check. The
exclusion is one pathspec, not a second contract: any leak outside that one file is still caught, and
the file's only content is the fixture.

**A fabricated specimen must not reach the file through a shell.** The fixture above crosses none, so
this bites only where a run needs a specimen the fixture does not hold — an untracked file, a one-off
reproduction, a class being added. Sent through a command line, such a line can arrive one backslash
short and stop being the form it was meant to be. **Quoting is not the escape:** the byte is gone
before any shell construct sees the text, so a quoted heredoc — the device whose entire purpose is to
be literal — loses it too, and so does escaping the escape. Write the specimen with something that
never puts it on a command line. Two of the must-catch lines carry backslashes, and the UNC one
is where this was first hit
([T-035](../tasks/T-035-warn-that-a-fabricated-specimen-must-not-cross-a-shell.md) reproduced all
three shell routes failing and the direct write surviving).

**So make the specimen prove itself before it judges anything.** Damaged text is indistinguishable
from intended text by reading, which is the whole difficulty: match the pattern against the specimen
file first and confirm every class fires, and compare the stored bytes against the text as written —
that comparison is what identified it originally
([T-034](../tasks/T-034-let-the-pre-publish-check-see-files-not-yet-tracked.md)). Until it passes, a
class that stays quiet is a transport failure and not a finding. This matters because the damage
presents as a **false negative attributed to the pattern**: a run catching every class but one reads
as a hole in the branch that did not fire, and the repair it invites is loosening a branch that was
already correct.

**Three limits, all deliberate.** A drive path is only matched with **two or more segments** after the
letter; a single-segment one is let through, because that form collides with ordinary text such as a
`d:\n` escape inside a code string — and a check that cries wolf gets ignored, which is worse than a
narrow one. (Do not write an example drive path here to illustrate that: the check reads this file
too, and an illustration is indistinguishable from a leak.) Second, **a dotted four-part version
number fires the IP branch** — a kernel or build string in a task record will trip it, and nothing
has leaked when it does; elide a component and move on. Requiring valid octets does not fix it,
because a version's parts are under 256 too, and it triples the branch (T-058). And third, **a
real name or a client project is not mechanically detectable at all**: that half is the label
discipline in `../CLAUDE.md`, and it holds only if every new identity goes into
`control/LOCAL-CONTEXT.md` rather than into a task.

The pattern was verified by being made to fail, and the fixture that did it is the one named above
rather than a transcript pasted into a task — which is what T-018 was raised to fix, after the pasted
copy left a real drive path in the tracked tree and made the documented "prints nothing" unreachable.
**Two failure shapes to expect if you edit it**: a branch that matches `http://` and a `d:\n`
escape, and a branch ending in `\\`, which grep reads as an escaped `|` and which silently swallows
everything after it. Both are invisible on a clean tree, which is why the fixture above exists.

## 7. What a release note must not omit

**The test: every task the release closed that an adopter would notice is either described in the
note or consciously waived.** Not a list of what a note must contain — §1's argument against a
generated changelog stands, and a note naming 47 tasks is worse than one describing eight changes
well. This bounds what may be left out, which is the only half that can go wrong silently.

The set comes from **what the release ships**, never from a label on it, and never from memory:

```bash
RANGE=<previous tag>..HEAD
( cd "$(git rev-parse --show-toplevel)" && {
    git log "$RANGE" --format='%x40COMMIT' --name-only | awk '
      /^@COMMIT$/ { if (ship) for (i = 1; i <= n; i++) print t[i]; n = 0; ship = 0; next }
      /^plugin\// { ship = 1 }
      /^tasks\/T-[0-9]+.*\.md$/ { t[++n] = $0 }
      END { if (ship) for (i = 1; i <= n; i++) print t[i] }'
    { git grep -E '^status:' "${RANGE%%..*}" -- 'tasks/T-*.md'; echo
      git grep -E '^status:' "${RANGE##*..}" -- 'tasks/T-*.md'; } | awk -F: '
      !NF { end = 1; next }
      { match($2, /T-[0-9]+/); id = substr($2, RSTART, RLENGTH); shut = $4 ~ /^ *(done|cancelled) *$/ }
      !end && !first[id]++ && shut { before[id] = 1 }
      end && !last[id]++ && shut && !(id in before) { print $2 }'
  } | sort -u | while IFS= read -r f; do [ -f "$f" ] && echo "$f"; done | xargs awk '
    FNR == 1 { head = ($0 == "---"); split("", v); next }
    head && $0 == "---" {
      head = 0
      if (v["status"] ~ /^(done|cancelled)$/) print (v["adopter_visible"] ? v["adopter_visible"] : "UNMARKED"), v["id"] }
    head { k = $0; sub(/:.*/, "", k); x = $0; sub(/^[^:]*: */, "", x); sub(/ *$/, "", x); if (!(k in v)) v[k] = x }
  ' | sort -u )
```

It prints one `<mark> <id>` line per closed task the release ships, and a few that ship nothing and say
`no`. **A task is listed when a commit in the range changed both its record and something under
`plugin/`, or when it was closed inside the range.** The second half finds work whose record and files
arrived in different commits, as from a branch: the largest change of 0.7.0 was one
([T-279](../tasks/T-279-let-the-release-rule-see-a-task-whose-record-and-files-changed-in-different-commits.md)).
For the first half, an install copies exactly that
subtree ([T-053](../tasks/T-053-decide-the-plugin-s-boundary-and-what-its-skill-may-p.md)), so the
`plugin/` half is the release, and the commit is what ties a shipped file to the work that produced
it. No label is consulted, which is the point: a task carrying `M1` and a task carrying `M6` are
found by the same query if they both shipped.

**Why not the milestone.** The rejected alternative is keying on `--work_package <milestone>`, which
cannot see a task that shipped inside the release window while carrying an older label. Measured while
cutting `0.6.0`: the milestone query returned 72 tasks and the rule above returns 104, a strict
superset containing every one of the 72. Among the 32 it adds is
[T-006](../tasks/T-006-package-document-and-publish.md) *"Package, document and publish"*, closed
under `M1` and carrying 23 shipped files changed after the `v0.5.0` tag, which the milestone query
would have dropped from the note with nobody choosing to drop it. The decision and what it rejected
are in
[T-243](../tasks/T-243-key-the-release-note-rule-on-what-the-release-ships-not-on-a-milestone-label.md).

**Judgement happens once, on the task, at the time the work is understood** — not months later while
writing prose about a release. The field is `adopter_visible`, named in this project's
`.taskmd/config.md`, and its test is: *would someone who installed the plugin see different output,
receive a different file, or have to act differently?* This repository's own tests, backlog grouping,
CI decisions and instruction files are `no`.

**An unmarked task blocks the note, and does not pass as `no`.** Absent means nobody judged it, which
is a different fact from *judged and not visible*. Two states would let an unexamined task default
quietly out of the note, which is the failure this rule exists to stop. Before tagging, these three
counts must sum to the number of lines the command printed:

```bash
... | grep -c '^yes '
... | grep -c '^no '
... | grep -c '^UNMARKED '
```

A filter cannot report what it failed to see, so the sum is the thing that shows nothing was skipped.
`UNMARKED` must be zero before tagging. Two records keep the count from growing again, and they cover
different halves:
[T-245](../tasks/T-245-prompt-the-adopter-visible-judgement-at-the-moment-a-record-closes.md) put the
prompt in the templates, which reaches every record created after it, and
[T-251](../tasks/T-251-give-the-open-records-the-adopter-visible-prompt-they-predate.md) put it in the
records that were already open, which the templates could never reach.

### What this rule cannot judge

These limits are stated here rather than left for the writer to discover:

- **It cannot tell whether a sentence describes a given task.** The command produces a checklist; a
  person maps prose onto it. `v0.4.0`'s note carries the concrete case — *"the first adopter's seven
  recommendations"* covers seven tasks as a group and names none of them, and whether that counts as
  mentioning them is not a decision any check can make.
- **It cannot see files that changed after their task closed.** If a task was closed before the previous
  tag, and a later commit changes what it shipped without touching its record, neither half finds it.
  `git diff --stat <previous tag>..HEAD -- plugin/` shows such a file; read it beside the list.
- **It cannot see a task nobody marked.** That is why the counts above must sum, and why an absent
  value blocks rather than defaults.

So this is a rule with a command behind it, not a gate. §5's precedent applies: a stated rule nobody
enforces still beats an unwritten one.

### The opening sentence claims nothing

A note does not open by claiming to cover the milestone. `v0.4.0`'s *"Everything grouped as the v0.2
milestone"* is true of the milestone and false of the note, and it is the clause that turns an
omission into a defect rather than an editorial choice. Dropping it makes the note honest about
being a selection — which is what the rule above then bounds.
[T-133](../tasks/T-133-decide-what-to-do-about-a-published-release-note-that-breaks-the-rule.md)
governs the published notes that predate this: a dated public record is not rewritten.

**Worked example, `v0.4.0`.** The rule requires 31; the note names no task ids at all, and ten are
identifiable from its descriptions. At least twenty-one adopter-visible changes went unmentioned,
against the six a hand-sample found. The measurement is in
[T-135](../tasks/T-135-derive-what-a-release-note-must-cover-from-the-tasks-it-ships.md) §3 and is
not repeated here.

## 8. When to spend a version bump

**One bump per batch, never per fix.** A bump exists because `claude plugin update` compares version
strings: a directory install whose manifest never changes reports "already at the latest version"
and keeps serving the snapshot it copied. Confirmed by the maintainer on 2026-08-10, against the
strongest case for the alternative — an adopter updating for something unrelated meets a new failure
class.

**A bump is not a milestone.** Some are taken mid-milestone to get fixes out, so a version number
says what shipped and a milestone label says what the work was scheduled into. §7 reads the first.

**Push `master` only together with a release, or when nothing that an install copies has changed.** Whoever installs from the marketplace gets what is on
`master`, under the version number that `plugin.json` holds. If `master` moves without a new number, two
different installs carry the same one, and `claude plugin update` tells the older that it is up to date. So
raise the number in the batch that is pushed, and push the tag with it.

The second case is for the pages that people read on GitHub, which shows those of `master`. Every install stays what it was, so the number
still tells the truth. This has to print nothing:

```bash
git diff --stat <last tag> HEAD -- plugin .claude-plugin
```

Decided by the maintainer on 2026-12-29 ([T-295](../tasks/T-295-review-and-enrich-what-taskmd-shows-on-github.md)).

Unreleased work is pushed to the branch `next`, task by task. The test workflow runs there as well, and nobody
installs from it. A release merges it into `master`. Decided by the maintainer on 2026-12-28
([T-276](../tasks/T-276-decide-what-an-install-between-two-releases-is-called.md)).
