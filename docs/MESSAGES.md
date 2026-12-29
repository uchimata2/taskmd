# What `taskmd check` tells you

Look here when `check` or `index` printed a line and you want to know what it means and what to do about it. If you're new,
start with the [README](../README.md).

`taskmd index` writes the table of all tasks, called the index here, and then prints the same report as `check`, with the same exit code.
`check` writes nothing.

| Exit code | Meaning |
| :---: | :--- |
| 0 | No problem. There may still be advice |
| 1 | At least one problem |
| 2 | It couldn't start: no project here, an error in the settings (`CONFIG ERROR`), or an option it doesn't know |

A clean run is one line, and it says how many tasks were read. So an empty project reads as `0 task(s)`, and not as a success
you can't explain. `taskmd check --counts` adds what else was read and what was skipped.

## Problems

<!-- taskmd:problems -->
**A task can't be read, or not all of it**

| Line | It means | What to do |
| :--- | :--- | :--- |
| `NOT LOADED` | A file looks like a task and can't be read as one. The line says why: no closing `---`, no id, not UTF-8 | Repair the file. Until then no list shows it |
| `NO STATUS` | A task has no status, so it counts as closed | Give it one |
| `ID WIDTH` | The number in an id has the wrong number of digits, such as `T-0001` where ids are `T-001` | Correct the id |
| `DUPLICATE ID` | Two files have the same id, and only the first is read | Give one of them the next free number |
| `PARKED TASK` | A task lies in a folder that starts with `_` or `.`, where nothing looks | Move it back into your task folder, usually `tasks/`. To put a task out of the way, close it |
| `SECOND VALUE` | A field is written twice, or a task names two parents. Only one is used | Remove the other |
| `VOCABULARY` | A value isn't among those your settings allow | Use one of the values that the line lists |
| `MALFORMED DATE` | A value has the shape of a date and is none, such as `2026-13-45` | Correct it |

**A link between tasks is wrong**

| Line | It means | What to do |
| :--- | :--- | :--- |
| `DANGLING` | A task names another one that doesn't exist | Correct the id |
| `CYCLE` | Tasks wait for each other in a circle, so none can start | Remove one of the links |
| `NO BLOCKER` | A task says it's blocked, and not by what | Name the task it waits for. If it waits for a person, use `waiting_on` |
| `CLOSED PARENT` | A task is closed while a part of it is still open | Finish or cancel the part, or open the parent again |
| `STORED DERIVED` | A task stores something that taskmd works out, such as its children | Delete that field |

**A task is closed and not finished**

| Line | It means | What to do |
| :--- | :--- | :--- |
| `MISSING OUTPUT` | A closed task lists a file it produced, and the file isn't there | Bring the file back, or correct the path if it moved |
| `ABANDONED SLOT` | A closed task still has a line of the template that nobody filled in, such as `<criterion 1>` | Fill it in, or say why there's nothing |

**A document is wrong**

| Line | It means | What to do |
| :--- | :--- | :--- |
| `STALE INDEX` | The index doesn't match the tasks any more | Run `taskmd index` |
| `BROKEN LINK` | A link in a document leads to a file that isn't there | Correct the link |
| `IGNORED LINK` | The file is there for you, but git ignores it, so nobody who clones the project gets it | Commit the file, or write its path as text and not as a link |
| `WIDE ROW` | A table row has more cells than its header. Markdown drops the rest, and nobody sees that text | Join the cells. A vertical bar inside a cell is written `\|`, also in code |

**The template is wrong**

| Line | It means | What to do |
| :--- | :--- | :--- |
| `TEMPLATE FIELD` | The template has a field or a value that every copy of it would get wrong | Correct the template |
| `TEMPLATE UNREACHABLE` | A file looks like a template and lies where nobody finds it | Put it directly into the task folder, with a name that starts with `_` |
<!-- taskmd:end-problems -->

## Advice

These four don't change the exit code. Each names something that is allowed and often not meant.

<!-- taskmd:advisories -->
| Line | It means | What to do |
| :--- | :--- | :--- |
| `CONFIG DRIFT` | You have settings of your own, and the ones that come with taskmd have gained something since | Copy it into yours if you want it. Yours are used instead of the others and not together with them, so nothing new reaches you by itself |
| `DUPLICATE INDEX` | There's a second table of your task ids in a file, beside the one that taskmd writes. It is often left over from an older tool | Delete it. If you keep it on purpose, put `<!-- taskmd:reader-table -->` into the file |
| `LABEL SHAPE` | A label for a group of tasks looks like a version number, such as `v0.2` | Give it a name, such as `spring`. Sooner or later there's a release `v0.2.0` with something else in it |
| `SECTION REF` | A text points to a section, as in *guide.md §4*, and the document has no such section | Correct the number |
<!-- taskmd:end-advisories -->

## What it reads

**The documents that somebody gets who clones your project**, task files included. What git ignores isn't read, and `--counts` says how much that was.
Without git it reads the whole folder and says so.

**Only links in Markdown link syntax are followed.** A path in a sentence or in a code block isn't checked. A task says what was so
on a certain day, and a path in it was often right then. If you had a link checker that looks at such paths, taskmd doesn't replace
that part of it ([T-092](../tasks/T-092-decide-whether-a-bare-path-in-prose-is-a-reference.md) has the measurements).

**A link to a folder is fine as long as the folder is there.** Git doesn't list folders, so it can't say whether a clone has one.

**Your private notes aren't checked.** If git ignores a file, the links inside it are yours to look after.

## Some rules in detail

**`ABANDONED SLOT`** looks at closed tasks only. In an open one, an empty section is simply not done yet. It knows the lines from your own
template, so a project without a template doesn't have this rule. Such a line quoted in a code block doesn't count.

**`MALFORMED DATE`** goes by the shape of a value and not by the name of the field. `2026-3-4` is a date. A date that exists and is
wrong can't be found by any rule.

**`WIDE ROW`** says nothing about a row with too few cells, or with an empty one at the end, because no text gets lost there.

**`SECTION REF`** needs the document right before the mark: a link, a file name or a task id. Without its ending, a name counts only in
capitals, as in *METHOD §4*, because a word such as `check` is more often a command. In `§3.1 and §3.3` the second belongs to the
same document as the first. Marks with no document beside them are counted in `--counts` and not guessed. `§1.5` may be
the fifth point of a list in section 1. In code the mark is only text.

**`LABEL SHAPE`** goes by the shape of a value, too, so it works for whatever field you group your tasks by.
