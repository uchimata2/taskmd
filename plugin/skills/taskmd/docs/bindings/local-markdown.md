# Binding: local Markdown files

One file per task, in one folder. The front-matter holds the facts and the body holds the content. This implements
[`../BINDING.md`](../BINDING.md) and serves [`../METHOD.md`](../METHOD.md).

---

## Assumptions this binding makes

Claims about **your project**. Check them before you adopt.

1. **Your process regenerates the index after every write.** The index is a generated file, `README.md` in the task folder.
   It is out of date as soon as a task changes; see *After any write*.
2. **Your project keeps no other derived view of its tasks.** A board or a spreadsheet fed from them is not known here,
   and nothing keeps it current.
3. **Only one person or agent creates tasks at a time.** The next number is read from the folder, so two branches can
   take the same one. `index` reports it once both files are in one folder.
4. **Your project is content for finished tasks to stay in the task folder.** Moving one breaks every link to it.
5. **Somebody makes the task folder before the first command runs.** No command creates it, and every command refuses to
   run without it.
6. **Every note in your task folder is UTF-8, is not named like a task, and has no `id` and no `title` in its
   front-matter.** With an id that fits yours it becomes a task, silently if it has a `status` too. Any other id, a title
   alone, another encoding, or a name like `T-009-notes.md` while no task has that id, is reported.

The homes of METHOD §6: **the task** is the file; **its recorded properties** are the front-matter; **which tasks exist,
and their state,** is derived; **the method** and **the project's conventions** are documents outside the task folder.

What METHOD §1 rule 5 asks before closing: **the outcome** is the files named in `deliverables`; **the record** is the file
with its log; **the evidence** is in its implement section. A decision or an analysis may stand in the task itself, and
then the field stays empty unless other files were produced as well. `check` sees only the files, and only once the task is
closed. So a clean `check` is needed for closing and does not show that the evidence is there.

**Backend limits: none.** A file can hold any field, any link and any content.

---

## Configuration this binding reads

`tasks_dir`, `id_field`, `id_prefix`, `id_width` and the edge table, from the project's settings. Give `id_width` a number:
you write the ids here yourself, and the width is what makes a mistyped one an error and not a file in no view.

---

## Operations

**find**: the file whose front-matter `id` is the one asked for. Names are `<id>-<slug>.md` by convention and are never
matched. For anything that is not an id, search the titles and report every candidate.

**read**: `taskmd context <id>`. It prints what is derived, with the links in both directions, and then the file whole.
The file alone lacks the far end of its links. Where a shell cuts a long output, the end of the file is what is missing.

**create**:

1. Take the highest id in the folder, finished tasks included, plus one, padded to `id_width`. Read it immediately
   before you write the file, and never from an earlier look.
2. Copy the project's template, a Markdown file directly in `tasks_dir` whose name starts with `_`. Without one, write
   the front-matter, a section for each of the four phases, and a **log**: one line for each change of status or phase,
   with the date and the reason. A task needs `id`, `title` and `status`. A new one is `proposed`, in the phase `specify`.
3. Write the links in the same edit, such as the parent of an audit finding.
4. Run `taskmd index`. `DUPLICATE ID` means that somebody else took the number: take the next one.

In a template, `<...>` is a slot to fill and `a | b` lists the allowed values, all of them. Fill every slot before the
task closes. If a phase never ran, say so there. In a closed task `check` reports a whole line of the template's body that
nobody changed, as `ABANDONED SLOT`. It does not see a slot inside a line you did change, or one in the front-matter.

**update**: edit the file in place. Change only what you mean to, and keep fields you do not know. Add to the log and
never rewrite it. Then run `taskmd index`.

A task that waits for a person, or for anything that is not a task, says so in the field `waiting_on`, as in
`waiting_on: Ann, for the price`. Remove it when the answer is there. `taskmd list --open --without waiting_on` leaves
such tasks out. A project with settings of its own first names the field in their `context_fields`.

**reference**: the id, with a relative link to the file.

**enumerate**: every `.md` file under `tasks_dir` whose id matches, finished tasks included, except in folders whose name
starts with `_` or `.`. A file that was meant as a task and is none is reported and not dropped in silence: an id of the
wrong width, a second file with the same id, a task in one of those folders (`PARKED TASK`), and a file with no usable id,
no closing `---` or an encoding other than UTF-8 (`NOT LOADED`). A second parent, or a field written twice, is reported as
`SECOND VALUE`, because only one of the two is used. To put a task out of the way, close or cancel it.

### Declared outputs

`deliverables` lists the paths a task produced. `check` looks for them once the task is closed.

- **A file was moved**: change the path in the front-matter, on closed tasks too. Leave the body as it is.
- **A file was deleted**: bring it back, or write in the task what happened. Do not change the field only to quiet `check`.
- **The task was cancelled**: empty the field, because nothing was produced.
- **An ignore rule keeps the file out of every clone**: declare it all the same. `check` does not fail on it, and
  `check --counts` says how many there are.

### What the validator cannot check here

<!-- taskmd:cannot-occur -->
**Nothing. Every class `check` reports can occur on this backend, and every one of them runs.** This
is the backend the validator was written for: a task is a file, the index is a generated file, and
there is no service in the way — so `DUPLICATE ID` is possible because you choose the ids,
`STALE INDEX` is possible because the index is materialised, `PARKED TASK` is possible because there
are folders to park one in, and the template classes are possible because the template is a file in
`tasks_dir`. The rest apply — including `CLOSED PARENT`, judged when that class was added on
2026-08-22: a task file marked `done` or `cancelled` with an open task naming it as `parent` is two
ordinary files, and nothing about this backend prevents it.
<!-- taskmd:end-cannot-occur -->

### After any write

```bash
taskmd index
```

A write is not finished until this has run, and it is yours to run. It rebuilds the index and then reports what `check`
would: one line and exit 0, or a line for each problem and exit 1. Lines of advice may follow either, and do not change
the exit code. The index is written either way, except over an index file that is not UTF-8: that one is left as it is, and
the report says so.

`taskmd check` reports the same and writes nothing. `--counts` on either prints how much was read and what was not. A
project that sets `after_write` has its own command run between the write and the report.
