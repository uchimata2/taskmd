---
# ---------------------------------------------------------------- identity
id_field: id               # front-matter field holding the task id
id_prefix: T-              # ids are <prefix><zero-padded number>
id_width: 3                # pad width, so T-007 rather than T-7; `none` if a backend allocates them
title_field: title         # one-line name, shown in every generated view
tasks_dir: tasks           # where task files live, relative to the project root; must exist

# ------------------------------------------------------------------ status
status_field: status       # which vocabulary below carries open/closed meaning
open_statuses: [proposed, specified, planned, in_progress, blocked, review]
blocked_status: blocked    # the value meaning "held up"; `none` if the project has no such value

# ------------------------------------------------------------- deliverables
deliverables_field: deliverables   # field listing the paths a task produces; `none` to not track them

# ---------------------------------------------------------------- ordering
value_field: business_value  # estimated worth; `none` to not order by it
effort_field: effort         # estimated cost; `none` to not order by it

# ------------------------------------------------------------------- hooks
after_write: none          # command taskmd runs after it writes a file; `none` for no hook

# ------------------------------------------------------------------- views
context_fields: [status, phase, type, work_package, owner, waiting_on]
index_columns: [work_package, status, phase]
---

# taskmd: the default settings

A project without a `.taskmd/config.md` uses this file as it is. This is also the only description of what the settings
mean. To change any, write your own `.taskmd/config.md` with every setting above and both tables below. The explanations
need not be copied.

Your file **replaces** this one and is not merged with it. A setting this file does not name is an error, and so is one
you leave out. ` # ...` after a value is a comment. A list is `[a, b]`, or one `- a` on each line.

## Edges

The links between tasks. `Field` is what a task stores. `Derives` is the name of the other direction, which is computed and
never written down. Store a dependency on the task that is blocked.

| Field | Kind | Derives |
| :--- | :--- | :--- |
| parent | hierarchy | children |
| blocked_by | dependency | blocks |
| related | soft | - |

There are exactly three kinds. A `hierarchy` field holds at most one id; the other two hold a list. A `soft` link shows on
both tasks whichever of them stores it, so it has no second name, and storing it on both is harmless.

## Vocabularies

The allowed values. `check` reports any other. Add a row to check another field, or delete a row to stop checking one. The
row that `status_field` names has to stay.

| Field | Values |
| :--- | :--- |
| status | proposed, specified, planned, in_progress, blocked, review, done, cancelled |
| phase | specify, plan, implement, review |
| type | analysis, decision, deliverable, research, fix, admin, audit |
| business_value | critical, high, medium, low |
| effort | xs, s, m, l, xl |

`open_statuses` names the statuses that count as open, and every other one is closed. When to write which is in
the skill's `METHOD.md`, under *The lifecycle*. A task is a `decision` when its
**outcome** is an answer that somebody else is waiting for, whatever else it changes. Replace any row that does not suit
the project.

## Task files

A field these settings do not name is kept and never interpreted, except that a value written like a date has to be one.
taskmd never writes a task file. Name the field in `context_fields` or `index_columns` to see it.

A title is shown as it is written. ` # ...` is a comment only after something taskmd reads: an id, a link, a path, a value
from the table above, a date or a list. In any other text it belongs to the text.

`tasks_dir` has to exist. No command creates it, and a missing folder is an error, not a project without tasks.

`id_width` is a number where you write the ids yourself, so that a mistyped one is reported. Set it to `none` only where a
tracker hands out the ids.

`blocked_status` names the status that means *held up by another task*. `check` reports a task that has it and names no
dependency. A task that waits for a person has no such status. It says so in `waiting_on`, a plain field.

`deliverables_field` names the field that lists the paths a task produced. `check` reports a path that does not exist, on a
closed task. Empty the field when a task is cancelled.

## Ordering

`list` puts tasks in this order:

1. **What can be started comes first.** Then the tasks with an open child, because that child may be all that is left of
   them. Last, the tasks with an open dependency. None of those can be finished yet, and most cannot be started. All are
   still listed, and a last column says `child open` or `blocked` wherever the project has such a task. `--json` always
   carries both, as `child_open` and `blocked`. taskmd cannot see whether a parent has work of its own left. Moving it
   back only while it is in review was refused, because no setting says which status or phase that is.
2. **Best value first**, where a task counts as much as the best task it holds up. A cheap blocker of an important task
   comes early.
3. **Least effort first.**
4. **Id.**

Value and effort rank in the order of their rows above. A task without an estimate comes after those that have one, and an
agent may fill the estimates in. Set `value_field` or `effort_field` to `none` to leave that step out.

**`list --sort <field>` puts one field in front of those four**, smallest first and tasks without one
last; the four keys break its ties. It is how a project that keeps a due date asks what is due next, once
`context_fields` names that field: like a filter, it takes only a field these settings name. An
enumerated field sorts in its declared order and any other as text, which is right for `YYYY-MM-DD`. A
task with no value takes the smallest among the open tasks it holds up, shown with a `*`, so a blocker
nobody dated is not found last.

## Views

`context_fields` and `index_columns` name what `context` and the generated index show, and take any field name. A column no
task has a value for is left out of both. In the index a dependency shows only what is still open, so its column goes once
nothing is. `list` prints every one of `index_columns`, used or not, because a script may read it. After the title it has
one more, `child open` or `blocked`, but only while the project has such a task (*Ordering*).

A field named there can be filtered on: `list --<field> <value>`. A field without a row under *Vocabularies* is matched
literally, so a mistyped value finds nothing and is not an error.

**`list --without <field>` selects the tasks that carry nothing in it**, for a link as much as for a value. A field named
like one of `list`'s own options cannot be filtered on, and `list --help` says so where it happens.

## The hook

`after_write` is a command of the project's own, such as a formatter or a consistency check. `index` runs it after it has
written the index, and before it reports what it checked. If it fails, `index` fails and shows its output.

Write a program and its arguments, not a shell line: `bash tools/audit.sh`, `pwsh -File tools/audit.ps1`. A first word with a
slash is a file in the project, and anything else is looked up on the path. Use forward slashes. One that could never run
is an error when the settings are read. taskmd sees only its own write, so it cannot react to an edit of a task file.

## Lines that are advice

They never change the exit code, and no setting turns them off.

<!-- taskmd:advisories -->
- `CONFIG DRIFT`: see the next section.
- `DUPLICATE INDEX`: a second table of your task ids, outside the generated part of the index. If you keep one on purpose,
  put `<!-- taskmd:reader-table -->` into its file.
- `SECTION REF`: a text names a document and a section, as in *guide.md §4*, and the document has no such section.
- `LABEL SHAPE`: a value such as `v0.2` or `2.1` reads as a version. A label for a group of work soon names a release that
  holds something else, so call the group `M2` or `hardening`. Three-part numbers and the two estimates are not reported.
<!-- taskmd:end-advisories -->

## When this file moves ahead of yours

A project that wrote its own settings does not see a value that is added here later. So `check` prints one line for each
row of yours that keeps some of the shipped values and lacks others. A row you deleted, or replaced completely, is not
compared.

## Adding a key to this file is a breaking change

Your settings file replaces this one, so every key must be **written**, and a **missing** key is an error. The day this file
gains a key, every project with its own settings fails until it adds the line. The error names the key, and its meaning is
in this file.

That is why some requests were refused: `check` knowing a task's phase, a field that is required at some status, and a check
of a value against a register. Each needs a new key. A project can check such things itself, from the task files. A link in
the body to a register is checked today.
