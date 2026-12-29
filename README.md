# taskmd

![Three Markdown files on the left. taskmd works out what comes next, what is waiting, and the index.](docs/images/taskmd.png)

You keep your tasks in a folder, one Markdown file each. Claude picks one up, works on it and writes down what happened.
taskmd reads the files and works out what comes next, what waits for what, and a
[table of all tasks](examples/newsletter/tasks/README.md) that nobody has to edit.

Say the newsletter can't go out before the photos and the text are ready. That's one line in the newsletter's file:

```yaml
id: T-001
title: Send the spring newsletter
blocked_by: [T-002, T-003]
```

You write it once. The file of the photo task says nothing about the newsletter, but ask taskmd about the photos, and you see what
is waiting for them:

<!-- taskmd:sample-context -->
```
$ taskmd context T-002
T-002  Get the photos from Ann
...
BLOCKS
  T-001        proposed    Send the spring newsletter
```
<!-- taskmd:end-sample-context -->

(The dots are lines I left out. This is from the [example project](examples/newsletter), and you can click through all of it.)

This pays off once a project outlives a single session: a course, a thesis, a house move, a codebase. For ten things to do
this week, a TODO.md is fine.

## Try it

You need [Claude Code](https://code.claude.com/docs) and Python 3 on your machine. It's tested with Python 3.12 to 3.14, on Windows and
Linux. Git is optional.

```bash
claude plugin marketplace add uchimata2/taskmd
claude plugin install taskmd@taskmd
```

Then start a new session in your project's folder and say what you want, for example:

> Set this project up with taskmd, and add a task for drafting the onboarding emails.

In an empty folder, that gave a `tasks` folder with the first task and the table, and a note in the project's `CLAUDE.md` on how tasks
are kept there. Then Claude asked who the emails are for and how many there should be.

**What it can touch:** the commands read the Markdown files of your project and write one file, the table. They never go online, and they
never change a task. Claude does that, with the permissions you give it, as with any other file. [Security](SECURITY.md) has the rest.

## A few days later

This is a real session, on a copy of the example project. It began with:

> Ann's photos have arrived, three of them, all 2400 pixels wide, and she wrote that we may use them. Finish that task. What comes next?

Half a minute later the photo task was done. Its file now says that the photos are big enough and that Ann agreed, and also that Claude hasn't seen
either of them itself. The newsletter was next, since nothing held it up any more. But Claude advised against sending it: the text
says *Saturday, March 21*, and in the coming year that's a Sunday.

## What you say, and what happens

| You say | Claude |
| :--- | :--- |
| *What should I work on next?* | Asks taskmd, and tells you which task and why |
| *Add a task for the onboarding emails* | Writes the file with the next free number, and links it to what it depends on |
| *Specify T-014* | Writes down what the result should be and how you'll both know it's good. Then it stops and shows you |
| *Take T-014 through to done* | Does all of it without stopping in between |
| *Check the handbook, and raise a task for each problem* | Collects what it finds in one task, and makes a new one for each problem that needs work |

## How it knows what's next

<!-- taskmd:sample-list -->
```
$ taskmd list --open
T-002	in_progress	-	implement	Get the photos from Ann	-
T-004	proposed	-	specify	Decide whether we still print a few copies	-
T-001	proposed	-	specify	Send the spring newsletter	blocked
```
<!-- taskmd:end-sample-list -->

Each line is one task: its number, its status, its phase and its title, and at the end whether something holds it up. A dash means that
there's nothing to say. The photos come first because the newsletter waits for them, and the newsletter's file says that it matters.

With four tasks, Claude could just as well read all the files. The 275 tasks this repository had in December 2026 were 4.9 MB. Starting one
of them took 14 KB of reading with taskmd, and 18 KB for its instructions. Without it, the task, the rules, the table and the linked
tasks were 199 KB. A session that has nothing to do with tasks reads a few lines about taskmd and the note in your `CLAUDE.md`.

## Four phases, and why they stop

```mermaid
flowchart LR
    S["specify<br/>what should come out?"] --> P["plan<br/>which steps?"] --> I["implement<br/>do it, and try it out"] --> R["review<br/>is it what we wanted?"]
```

Claude does the phase you asked for and stops, so you can say no before the work is done. If you'd rather not be asked, tell
it to take a task all the way, or write that rule into your project once.

For a small task, a phase is a line or two. [This one](examples/newsletter/tasks/T-003-write-the-text.md) is finished, and the whole file
fits on a screen.

## The catch

- **It's a way of working and not only a list.** Every task goes through the four phases, the small ones too. If you just want to tick things
  off, this is too much.
- **It's files and a command line.** No board, no app, no reminders, no time tracking.
- **Nobody has tried it on a Mac.** I don't know of a reason why it wouldn't work.
- **Two people who add tasks on separate branches can pick the same number.** taskmd tells you once both are in one folder, and you give one
  of them a new number.
- **It counts to 999** unless you change a setting. With 999 tasks as long as the ones here, `taskmd check` takes about a second and a half.
- **There's no import** from other tools.

**Why not GitHub Issues?** If other people report things to you there, stay with them. Files are better when the tasks belong to the work itself: they
change in the same commit, and Claude reads them without going online. If you'd like to work this way with issues all the same,
taskmd has [instructions for that](plugin/skills/taskmd/docs/bindings/github-issues.md), but the commands on this page are only for files.

## The commands

Claude runs these for you. To run them yourself, see [Installing](docs/INSTALL.md#in-your-own-terminal).

<!-- taskmd:commands -->
| Command | What it does |
| :--- | :--- |
| `taskmd list --open --limit 1` | The task to work on next |
| `taskmd context <id>` | One task, with everything that's linked to it |
| `taskmd index` | Writes the table of all tasks, then looks for mistakes |
| `taskmd check` | Looks for mistakes and writes nothing |
<!-- taskmd:end-commands -->

`list` can filter by any field, sort by one, and print JSON for a script: `taskmd list --help` has the details. If `check` prints a line you
don't understand, [look it up here](docs/MESSAGES.md).

## More

| | |
| :--- | :--- |
| [Installing](docs/INSTALL.md) | Updating and removing it, using it without the plugin, using it from a script |
| [What `check` tells you](docs/MESSAGES.md) | Every message, what it means and what to do |
| [The method](plugin/skills/taskmd/docs/METHOD.md) | What Claude goes by: the phases, the links between tasks, and when a task is done |
| [Settings](plugin/skills/taskmd/taskmd/defaults/config.md) | If your tasks need other fields, or other words for their status |
| [Another tracker](plugin/skills/taskmd/docs/BINDING.md) | Teaching Claude to work this way with a tracker that isn't files |
| [The tasks of taskmd itself](tasks/README.md) | Almost 300 of them, if you'd like to see a big one |

Something is wrong or missing? [Open an issue](https://github.com/uchimata2/taskmd/issues). If you want to change something yourself, start with
[Contributing](CONTRIBUTING.md).

MIT license, see [`LICENSE`](LICENSE).
