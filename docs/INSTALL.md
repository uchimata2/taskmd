# Installing taskmd

You need Python 3 on your machine. The tests pass with 3.12, 3.13 and 3.14.

## As a plugin

This is the way to prefer, because updates come through Claude Code.

```bash
claude plugin marketplace add uchimata2/taskmd
claude plugin install taskmd@taskmd
```

Start a new session afterwards. A session that is already running doesn't see a new plugin.

**Updating**, and then a new session again:

```bash
claude plugin marketplace update taskmd
claude plugin update taskmd@taskmd
```

**Removing it.** Your task files stay where they are, and they are still plain Markdown. The note in your project's `CLAUDE.md` stays too, so
take it out by hand:

```bash
claude plugin uninstall taskmd@taskmd
claude plugin marketplace remove taskmd
```

## Setting up a project

Ask Claude: *Set this project up with taskmd.* It follows [`adopt.md`](../plugin/skills/taskmd/adopt.md), and you can do the same by hand. The
one thing that has to exist is a folder:

```bash
mkdir tasks
taskmd check
```

<!-- taskmd:sample-check -->
```
OK - 0 task(s); structure and references only, not whether a spec or an outcome is good
```
<!-- taskmd:end-sample-check -->

If you run it outside a project, it says so and exits with 2.

The commands look for the project upwards from where you are, so they work in a subfolder too. `--root <path>` names another
project. The names of the fields and their values are settings: copy
[the default ones](../plugin/skills/taskmd/taskmd/defaults/config.md) to `.taskmd/config.md` in your project and change them there.

Three digits in an id are enough for 999 tasks. With more digits, `check` takes about two and a half seconds for 2000 tasks and seven for 5000
(measured on one Windows machine in December 2026, with tasks as long as the ones in this repository).

## In your own terminal

Claude Code gives `taskmd` to the shell that Claude uses, and not to your own terminal. To type the commands yourself, clone the
repository and put its folder `plugin/bin` on your path:

```bash
git clone https://github.com/uchimata2/taskmd
```

Then `taskmd list --open` works in any project, in a Linux shell as well as in PowerShell and cmd.

## As a plain skill, or for a script

Copy the folder [`plugin/skills/taskmd/`](../plugin/skills/taskmd) so that it lies at `~/.claude/skills/taskmd/`. It holds everything it
needs, and there is no path to edit. Then this works from any project:

```bash
mkdir tasks
~/.claude/skills/taskmd/taskmd.sh check
```

```powershell
mkdir tasks
powershell -NoProfile -ExecutionPolicy Bypass -File $HOME\.claude\skills\taskmd\taskmd.ps1 check
```

The PowerShell line is long because Windows doesn't run script files until somebody allows it. This allows one run and changes no
setting.

**A release script or a git hook needs this way**, because nobody tells it where Claude Code keeps its plugins. Here you chose the folder,
so you know the path.

**Did the copy arrive whole?** Let it check its own folder:

```bash
mkdir ~/.claude/skills/taskmd/tasks
~/.claude/skills/taskmd/taskmd.sh check --counts --root ~/.claude/skills/taskmd
```

```powershell
mkdir $HOME\.claude\skills\taskmd\tasks
powershell -NoProfile -ExecutionPolicy Bypass -File $HOME\.claude\skills\taskmd\taskmd.ps1 check --counts --root $HOME\.claude\skills\taskmd
```

`OK`, with a number in the teens before `document(s)`, means that every document is there. If one is missing, you get `BROKEN LINK`
with its name. If a part of the program is missing, you get an error from Python. It can't notice a file that `check` itself doesn't use:
`classes.py`, `version.py`, `__init__.py`, or the launcher for the other system. You can delete the empty `tasks` folder afterwards.
