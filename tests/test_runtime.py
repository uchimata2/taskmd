#!/usr/bin/env python
"""Proof for T-011: the project is found from the repository, and its hook is run and reported.

Two halves, and each is written so the thing it claims can fail.

*Discovery* — every other test in this suite passes `--root`, which is exactly the case T-011
exists to remove: a clone has to work when nobody names a path. So these tests change the working
directory and pass no flag, which is the only way to tell a resolved root from a lucky one.

*Hooks* — the failing hook and the missing hook are the tests that matter. A hook mechanism that
has only ever been watched succeeding proves that a command can be run, not that a project can
rely on it (R-16).

  python tests/test_runtime.py
"""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = os.path.join(ROOT, "plugin")                    # the plugin root: what an install receives
PKG = os.path.join(PLUGIN, "skills", "taskmd")           # the skill directory (T-083)
sys.path.insert(0, PKG)

from taskmd import cli  # noqa: E402

FIXTURES = os.path.join(ROOT, "tests", "fixtures")

CONFIG = """---
id_field: id
id_prefix: T-
id_width: 3
title_field: title
tasks_dir: %(tasks_dir)s
status_field: status
deliverables_field: none
blocked_status: none
value_field: none
effort_field: none
after_write: %(after_write)s
open_statuses: [proposed]
context_fields: [status]
index_columns: [status]
---

## Vocabularies

| Field | Values |
| :--- | :--- |
| status | proposed, done |
"""

TASK = "---\nid: T-001\ntitle: Something to index\nstatus: proposed\n---\n\n# T-001\n"


def run(*argv):
    """Call the CLI the way a shell does, capturing what a user would see.

    A hook's output is captured by the command rather than inherited, so it lands in this buffer
    like everything else. That is a design choice being relied on, not an accident — see
    `cli.run_after_write`.
    """
    import io
    buffer = io.StringIO()
    stdout, sys.stdout = sys.stdout, buffer
    try:
        code = cli.main(list(argv))
    finally:
        sys.stdout = stdout
    return code, buffer.getvalue()


class Sandbox(unittest.TestCase):
    """A throwaway project, and a working directory that is always put back."""

    def setUp(self):
        self.tmp = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.addCleanup(os.chdir, os.getcwd())

    def project(self, where=None, tasks_dir="tasks", after_write="none", config=True):
        base = os.path.join(self.tmp, where) if where else self.tmp
        if config:
            cli.write(os.path.join(base, ".taskmd", "config.md"),
                      CONFIG % {"tasks_dir": tasks_dir, "after_write": after_write})
        cli.write(os.path.join(base, tasks_dir, "T-001-x.md"), TASK)
        return base

    def subdir(self, base, *parts):
        folder = os.path.join(base, *parts)
        os.makedirs(folder)
        return folder


# ------------------------------------------------------------------------------- discovery

class FindsTheProject(Sandbox):
    """Criterion 6: the root resolves from the repository, not from the working directory."""

    def test_a_command_run_from_a_subdirectory_finds_the_project(self):
        base = self.project()
        os.chdir(self.subdir(base, "docs", "notes"))
        code, out = run("check")
        self.assertEqual(code, 0, out)
        self.assertIn("1 task(s)", out)

    def test_a_project_with_no_config_at_all_is_still_found(self):
        """The case the shipped default exists for, and the one a config-only marker would miss:
        this repository has no `.taskmd/`, so a rule keyed on it would fail on the very tree that
        has to prove the feature."""
        base = self.project(config=False)
        os.chdir(self.subdir(base, "deep", "deeper"))
        code, out = run("check")
        self.assertEqual(code, 0, out)

    def test_a_project_that_renames_its_tasks_folder_is_found_by_its_config(self):
        base = self.project(tasks_dir="issues")
        os.chdir(self.subdir(base, "sub"))
        code, out = run("check")
        self.assertEqual(code, 0, out)

    def test_outside_any_project_it_says_so_rather_than_guessing(self):
        empty = os.path.join(self.tmp, "not-a-project")
        os.makedirs(empty)
        os.chdir(empty)
        code, out = run("check")
        self.assertEqual(code, 2, out)
        self.assertIn("No taskmd project", out)
        self.assertIn(".taskmd/config.md", out)
        self.assertIn("tasks", out)

    def test_the_nearest_project_wins(self):
        """A fixture project inside a repository is a project in its own right — the same rule
        `check` already uses to keep this repository's broken fixtures out of its own report."""
        outer = self.project()
        inner = self.project(where=os.path.join("tests", "inner"), tasks_dir="issues")
        os.chdir(self.subdir(inner, "sub"))
        code, out = run("index")
        self.assertEqual(code, 0, out)
        self.assertTrue(os.path.isfile(os.path.join(inner, "issues", "README.md")))
        self.assertFalse(os.path.isfile(os.path.join(outer, "tasks", "README.md")))

    def windows_folder(self):
        """A folder that this process takes for the Windows folder, on any platform."""
        folder = self.subdir(self.tmp, "WinDir")
        for holder in ("", "System32"):
            os.makedirs(os.path.join(folder, holder, "Tasks" if os.name == "nt" else "tasks"))
        before = os.environ.get("SystemRoot")
        self.addCleanup(lambda: os.environ.pop("SystemRoot", None) if before is None
                        else os.environ.__setitem__("SystemRoot", before))
        os.environ["SystemRoot"] = folder.upper() if os.name == "nt" else folder
        return folder

    def test_the_windows_folder_is_no_project_although_it_has_a_tasks_folder(self):
        """T-288. cmd goes there by itself from a network folder, and a scheduled task starts below it, so
        each command reported `OK` on a project that is none."""
        folder = self.windows_folder()
        for where in (folder, os.path.join(folder, "System32"), self.subdir(folder, "Temp", "empty")):
            os.chdir(where)
            for command in (("check",), ("index",), ("list",), ("context", "T-001")):
                with self.subTest(where=os.path.basename(where), command=command[0]):
                    code, out = run(*command)
                    self.assertEqual(2, code, out)
                    self.assertIn("network folder", out)
                    self.assertIn("--root", out)
                    self.assertNotIn(self.tmp, out, "a message holds no path of this machine")
        self.assertEqual([], os.listdir(os.path.join(folder, "tasks" if os.name != "nt" else "Tasks")))

    def test_the_windows_folder_with_settings_of_its_own_is_a_project(self):
        """Somebody wrote those. Only the folder name proves nothing there."""
        folder = self.windows_folder()
        self.project(where="WinDir")
        os.chdir(folder)
        self.assertEqual(0, run("check")[0])

    def test_a_project_deeper_in_the_windows_folder_is_still_found(self):
        self.windows_folder()
        os.chdir(self.project(where=os.path.join("WinDir", "Temp", "work"), config=False))
        code, out = run("check")
        self.assertEqual(0, code, out)

    def test_another_folder_outside_a_project_does_not_hear_of_windows(self):
        self.windows_folder()
        os.chdir(self.subdir(self.tmp, "elsewhere"))
        code, out = run("check")
        self.assertEqual(2, code, out)
        self.assertNotIn("Windows", out)

    def test_the_root_flag_still_overrides_discovery(self):
        base = self.project()
        os.chdir(base)
        code, out = run("check", "--root", os.path.join(FIXTURES, "alt-project"))
        self.assertEqual(code, 0, out)
        self.assertIn("3 task(s)", out)

    def test_no_message_carries_an_absolute_path(self):
        """R-20 asks for identical output everywhere, which a resolved root quietly threatens:
        the moment the root stops being '.', anything printing it prints somebody's disk."""
        os.chdir(self.subdir(self.tmp, "nowhere"))
        outputs = [run("check")[1]]
        os.chdir(self.project(config=False))
        outputs.append(run("check")[1])
        outputs.append(run("context", "T-001")[1])
        for out in outputs:
            self.assertNotIn(self.tmp, out)
            self.assertNotIn(self.tmp.replace(os.sep, "/"), out)

    def test_the_config_a_command_used_is_named_relative_to_something(self):
        base = self.project(config=False)
        os.chdir(base)
        code, out = run("check", "--root", os.path.join(FIXTURES, "broken-config"))
        self.assertEqual(code, 2, out)
        self.assertIn(".taskmd/config.md", out)
        self.assertNotIn(FIXTURES, out)


# ----------------------------------------------------------------------------------- hooks

def non_python_hook(folder):
    """A hook in a language that is not Python, written for whatever shell this machine has.

    Criterion 4 is about the mechanism being language-free, so the honest test is one that picks
    the platform's own shell rather than one that skips where the shell it assumed is absent.
    """
    if shutil.which("bash"):
        cli.write(os.path.join(folder, "hooks", "after-write.sh"),
                  "#!/bin/sh\necho \"hook speaking, not python\"\n")
        return "bash hooks/after-write.sh"
    cli.write(os.path.join(folder, "hooks", "after-write.cmd"),
              "@echo off\r\necho hook speaking, not python\r\n")
    return "cmd /c hooks\\after-write.cmd"


def python_on_path():
    """The interpreter these fixtures name in a config, as a **bare name** (T-057).

    `sys.executable` cannot be used, for two reasons that are both properties of the resolver rather
    than accidents: it runs the declared line through `shlex.split`, which is POSIX-mode and eats
    the backslashes of a Windows path, and it treats a program containing a separator as a file
    *inside the project*, which an interpreter is not. A bare name goes through `shutil.which`,
    which is the route a real project's hook takes.

    The running interpreter's own basename is tried first, so the hook is the same Python as the
    suite. `python3` and `python` follow because an interpreter can be launched from a directory
    that is not on PATH. Both are needed: Ubuntu ships no `python` at all, which is the whole of
    T-057, and Windows usually has no `python3` that runs.
    """
    for name in (os.path.basename(sys.executable), "python3", "python"):
        if name and shutil.which(name):
            return name
    return None


PYTHON = python_on_path()
PYTHON_HOOK = "%s hooks/after-write.py" % PYTHON   # one fact; five call sites read it


class RunsTheProjectsHook(Sandbox):
    """Criteria 3 and 4: a declared hook runs, in any language, and its failure surfaces."""

    def setUp(self):
        if not PYTHON:
            self.skipTest("no Python resolves under any name a config could name; these tests "
                          "would be reporting on the machine rather than on the hook mechanism")
        Sandbox.setUp(self)

    def python_hook(self, folder, exit_code=0, says="hook ran"):
        cli.write(os.path.join(folder, "hooks", "after-write.py"),
                  "import sys\nprint(%r)\nsys.exit(%d)\n" % (says, exit_code))
        return PYTHON_HOOK

    def test_a_declared_hook_runs_after_the_write_and_its_output_is_shown(self):
        base = self.project(after_write=PYTHON_HOOK)
        self.python_hook(base)
        os.chdir(base)
        code, out = run("index")
        self.assertEqual(code, 0, out)
        self.assertIn("Wrote", out)
        self.assertIn("hook ran", out)
        self.assertLess(out.index("Wrote"), out.index("hook ran"),
                        "the hook is an *after*-write hook:\n%s" % out)

    def test_a_hook_that_fails_fails_the_command(self):
        base = self.project(after_write=PYTHON_HOOK)
        self.python_hook(base, exit_code=3, says="this project is inconsistent")
        os.chdir(base)
        code, out = run("index")
        self.assertEqual(code, 1, out)
        self.assertIn("this project is inconsistent", out)
        self.assertIn("3", out)

    def test_the_write_still_happened_when_the_hook_failed(self):
        """The hook runs after the write, so failing it reports a problem rather than undoing one.
        A reader who saw the command fail must not be left guessing whether the file was written."""
        base = self.project(after_write=PYTHON_HOOK)
        self.python_hook(base, exit_code=1)
        os.chdir(base)
        run("index")
        self.assertTrue(os.path.isfile(os.path.join(base, "tasks", "README.md")))

    def test_a_hook_written_in_another_language_runs(self):
        base = self.project()
        command = non_python_hook(base)
        cli.write(os.path.join(base, ".taskmd", "config.md"),
                  CONFIG % {"tasks_dir": "tasks", "after_write": command})
        os.chdir(base)
        code, out = run("index")
        self.assertEqual(code, 0, out)
        self.assertIn("hook speaking, not python", out)

    def test_the_hook_runs_with_the_project_as_its_working_directory(self):
        base = self.project(after_write=PYTHON_HOOK)
        cli.write(os.path.join(base, "hooks", "after-write.py"),
                  "import os\nprint('cwd-has-tasks:', os.path.isdir('tasks'))\n")
        os.chdir(self.subdir(base, "somewhere", "else"))
        code, out = run("index")
        self.assertEqual(code, 0, out)
        self.assertIn("cwd-has-tasks: True", out)

    def test_a_command_that_writes_nothing_does_not_run_the_hook(self):
        base = self.project(after_write=PYTHON_HOOK)
        self.python_hook(base)
        os.chdir(base)
        for command in ("check", "list", "context"):
            args = (command, "T-001") if command == "context" else (command,)
            self.assertNotIn("hook ran", run(*args)[1], "%s ran the hook" % command)

    def test_a_project_declaring_no_hook_is_unaffected(self):
        base = self.project()
        os.chdir(base)
        code, out = run("index")
        self.assertEqual(code, 0, out)
        self.assertNotIn("Hook", out)


class ReportsAnUnrunnableHookAtSetup(unittest.TestCase):
    """Criterion 5, and R-17: reported when the config is read, never mid-command."""

    BROKEN = os.path.join(FIXTURES, "broken-hook")

    def test_every_command_refuses_before_it_starts(self):
        for args in (("check",), ("index",), ("list",), ("context", "T-001")):
            code, out = run(*(args + ("--root", self.BROKEN)))
            self.assertEqual(code, 2, out)
            self.assertIn("CONFIG ERROR", out)
            self.assertIn("after_write", out)

    def test_it_names_the_declared_command_not_a_resolved_path(self):
        code, out = run("check", "--root", self.BROKEN)
        self.assertIn("hooks/after-write.sh", out)
        self.assertNotIn(FIXTURES, out)

    def test_index_did_not_write_before_refusing(self):
        readme = os.path.join(self.BROKEN, "tasks", "README.md")
        run("index", "--root", self.BROKEN)
        self.assertFalse(os.path.isfile(readme),
                         "the config was rejected, so nothing should have been written")

    def test_a_program_that_is_not_on_path_is_caught_too(self):
        """The other half of 'unrunnable': not a path in the project, and not on PATH either."""
        tmp = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, True)
        cli.write(os.path.join(tmp, ".taskmd", "config.md"),
                  CONFIG % {"tasks_dir": "tasks", "after_write": "definitely-not-a-program --check"})
        cli.write(os.path.join(tmp, "tasks", "T-001-x.md"), TASK)
        code, out = run("check", "--root", tmp)
        self.assertEqual(code, 2, out)
        self.assertIn("definitely-not-a-program", out)


# -------------------------------------------------------------------------------- launchers

class ThePluginShipsWhatItCites(unittest.TestCase):
    """T-064. Nothing under `plugin/` may send a reader to something an adopter does not receive.

    This is the sweep the boundary never had. T-053 drew the boundary and closed on a sweep for
    **links** that escape the subtree, which was honest and returned none — every escape it left
    behind was backticked prose or a code comment, and a link checker cannot see one. So this
    reads *references*: the requirement numbers, the repository's own papers by name, and any
    relative path that climbs out of `plugin/`.

    It lives here rather than in the always-loaded conventions because it has to run without
    anybody remembering to run it, which is the property the last sweep lacked.
    """

    #: What a reader inside the plugin cannot follow. `R-NN` and the numbered non-goals are
    #: `docs/SCOPE.md`'s numbering; SCOPE, BRIEF and CLAUDE are this repository's own papers,
    #: deliberately left outside the plugin. None of the four ships.
    ESCAPES = re.compile(r"\bR-\d+\b|\bnon-goal\b|\bSCOPE\.md\b|\bBRIEF\.md\b|\bCLAUDE\.md\b")

    #: The one place a name on that list means the reader's file and not ours: the guide that tells
    #: an adopter which file of their own takes the two rules (T-271).
    THE_READERS_OWN = {("plugin/skills/taskmd/adopt.md", "CLAUDE.md")}

    SUBTREE = PLUGIN  # the plugin root: exactly what an install receives. **Not the skill
    #: directory** — since T-083 the two are different, and narrowing this to the skill would stop
    #: reading `bin/` and the manifest without failing anything, which is the silent under-scan this
    #: project has now paid for three times.

    def plugin_files(self):
        for base, dirs, files in os.walk(self.SUBTREE):
            dirs[:] = [d for d in dirs if d != "__pycache__"]
            for name in sorted(files):
                if name.endswith((".pyc", ".png", ".gif")):
                    continue
                yield os.path.join(base, name)

    def test_no_file_in_the_plugin_cites_something_it_does_not_ship(self):
        offenders = []
        for path in self.plugin_files():
            try:
                text = cli.read(path)
            except (OSError, UnicodeDecodeError):
                continue
            for number, line in enumerate(text.splitlines(), 1):
                name = os.path.relpath(path, ROOT).replace("\\", "/")
                for found in self.ESCAPES.findall(line):
                    if (name, found) not in self.THE_READERS_OWN:
                        offenders.append("%s:%d cites %r" % (name, number, found))
        self.assertEqual([], offenders, "\n".join(offenders))

    def test_no_relative_path_in_the_plugin_climbs_out_of_it(self):
        """The other half, and the one T-053 did sweep — kept so the two cannot drift apart."""
        offenders = []
        subtree = os.path.abspath(self.SUBTREE)
        for path in self.plugin_files():
            if not path.endswith(".md"):
                continue
            base = os.path.dirname(path)
            for target in cli.LINK.findall(cli.read(path)):
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                resolved = os.path.abspath(os.path.join(base, target))
                if os.path.commonpath([resolved, subtree]) != subtree:
                    offenders.append("%s -> %s"
                                     % (os.path.relpath(path, ROOT).replace("\\", "/"), target))
        self.assertEqual([], offenders, "\n".join(offenders))


#: Answered once per process by `usable_bash`. `False` means "not asked yet"; `None` is a real
#: answer — no shell here can run these tests — and the two must not collapse into one.
_BASH = False


def shell_candidates():
    """Every `bash` on `PATH` in `PATH` order, then every `sh`, rather than the first of either.

    Taking the first is the whole defect (T-114). On a machine carrying more than one, which one
    wins is a property of the session, so a test that accepts it and stops is measuring the session.
    `sh` is scanned too because it is `how_to_run`'s documented fallback, and an unprobed fallback
    would leave the same hole under a different name.
    """
    seen, found = [], []
    for name in ("bash", "sh"):
        for entry in os.environ.get("PATH", "").split(os.pathsep):
            hit = shutil.which(name, path=entry) if entry else None
            if hit and os.path.normcase(hit) not in seen:
                seen.append(os.path.normcase(hit))
                found.append(hit)
    return found


def usable_bash():
    """The first candidate shell that can **run** a script named the way these tests name one.

    Probed by running it, never by recognising where it lives (T-114). A shell that cannot execute
    a script named in this platform's own form exits 127 with a message naming the script, so the
    absence of a usable shell arrives looking exactly like a defect in the shipped launcher — which
    is how one session read 185 passing tests and the next read 181 over the same commit.

    Says what it settled on, once, because a skip nobody can see is how a platform quietly stops
    being covered: when nothing works, the line names every candidate and why each was rejected.
    """
    global _BASH
    if _BASH is not False:
        return _BASH
    rejected = []
    with tempfile.TemporaryDirectory() as tmp:
        probe = os.path.join(tmp, "probe.sh")
        with open(probe, "w", newline="\n") as handle:
            handle.write("#!/bin/sh\necho taskmd-probe\n")
        for candidate in shell_candidates():
            try:
                run = subprocess.run([candidate, probe], stdout=subprocess.PIPE,
                                     stderr=subprocess.STDOUT, timeout=60)
            except (OSError, subprocess.SubprocessError) as exc:
                rejected.append("%s: %s" % (candidate, exc))
                continue
            if run.returncode == 0 and run.stdout.strip() == b"taskmd-probe":
                _BASH = candidate
                print("\nshell: %s - ran a probe script named the way these tests name one"
                      % candidate)
                return _BASH
            rejected.append("%s: exited %d, said %r"
                            % (candidate, run.returncode, run.stdout.strip()[:60]))
    _BASH = None
    print("\nshell: none of %d candidate(s) can run a script named the way these tests name one, "
          "so the launcher checks are SKIPPED and prove nothing here:\n  %s"
          % (len(rejected), "\n  ".join(rejected) or "no bash or sh on PATH at all"))
    return None


class Launchers(unittest.TestCase):
    """Criterion 2: the launchers carry no logic, so removing one changes nothing but the way in."""

    #: Comment markers, by extension. A launcher's *body* is what carries logic; its prose is
    #: allowed to say anything, and does.
    COMMENT = {".ps1": ("#",), ".cmd": ("rem", "@"), ".sh": ("#",), "": ("#",)}

    def entry_points(self):
        """Every file a user can invoke, **derived from the tree** rather than written down here.

        Two places, and they are two audiences: the plugin root is what a contributor with a clone
        types (`./plugin/bin/taskmd`), and `bin/` is also what the harness puts on a PATH.
        Deriving it is the point — a written pair is correct only until someone adds a third entry
        point, and the day that happens is exactly the day nobody remembers to extend the list
        (T-068).
        """
        found = [os.path.join(PKG, n) for n in sorted(os.listdir(PKG))
                 if n.startswith("taskmd.") and os.path.isfile(os.path.join(PKG, n))]
        bindir = os.path.join(PLUGIN, "bin")
        found += [os.path.join(bindir, n) for n in sorted(os.listdir(bindir))]
        return found

    #: A reference to a document, as either platform writes one. Not a list of paths: the shims'
    #: pointer is the thing under guard, so writing it here would be the second copy that drifts.
    POINTER = re.compile(r"(?:[.\w-]+[\\/])+[.\w-]+\.md")

    def shims(self):
        """The entry points that **delegate** — the ones in `bin/`, split off the ones they reach.

        Both halves are derived from `entry_points()` for its own reason: a third shim, or a
        launcher renamed, must arrive in this test without anyone remembering it exists.
        """
        bindir = os.path.join(PLUGIN, "bin")
        return [p for p in self.entry_points() if os.path.dirname(p) == bindir]

    def prose_and_body(self, path):
        """One entry point, split at its comment marker — the same split `COMMENT` documents."""
        markers = self.COMMENT[os.path.splitext(path)[1]]
        lines = cli.read(path).splitlines()
        keep = lambda comment: "\n".join(  # noqa: E731 - two filters over one list, read together
            ln for ln in lines
            if ln.strip() and ln.strip().lower().startswith(markers) is comment)
        return keep(True), keep(False)

    def test_each_shims_pointer_reaches_the_fallback_it_promises(self):
        """T-161. The one claim in either shim's prose that a reader can *follow*, and until now
        nothing read it.

        The two tests around this one are why it is needed rather than redundant: one **executes**
        the shims, so it sees behaviour and no prose at all; the other strips every comment first,
        on the ruling that a launcher's prose may say anything. So T-142 could replace a comment
        that had been false for weeks with one that can go false the same way, and the suite would
        stay green through both.

        **Resolving is not enough, and the weaker check is the tempting one.** The likelier failure
        is a `SKILL.md` that is still there and no longer carries T-099's fallback - the paragraph
        is what the stranded adopter came for, and the file is only where it lives. So the target
        must still name the launcher *this shim delegates to*, which is read out of the shim's own
        body: nothing here writes a path, a file name, or a sentence of the fallback."""
        checked = []
        for path in self.shims():
            name = os.path.relpath(path, PLUGIN).replace("\\", "/")
            prose, body = self.prose_and_body(path)

            pointed = set(self.POINTER.findall(prose))
            self.assertEqual(1, len(pointed),
                             "%s should name exactly one document - the way in that does not depend "
                             "on PATH - and names %s" % (name, sorted(pointed) or "none"))
            target = os.path.normpath(os.path.join(os.path.dirname(path),
                                                   pointed.pop().replace("\\", "/")))
            self.assertTrue(os.path.isfile(target),
                            "%s sends a reader who could not run the command to %s, which is not "
                            "there" % (name, os.path.relpath(target, PLUGIN)))

            delegated = [os.path.basename(p) for p in self.entry_points()
                         if p not in self.shims() and os.path.basename(p) in body]
            self.assertTrue(delegated,
                            "%s delegates to no launcher this tree has, so what its pointer must "
                            "still promise cannot be derived" % name)
            says = cli.read(target)
            for launcher in delegated:
                # `assertTrue`, not `assertIn`: the container is a whole document, and a failure
                # that prints it buries the sentence naming what went missing.
                self.assertTrue(launcher in says,
                                "%s points at %s for the way in that does not depend on PATH, and "
                                "that document no longer tells anyone to run %s"
                                % (name, os.path.relpath(target, PLUGIN), launcher))
            checked.append(name)
        self.assertTrue(checked, "no shim was examined; this test proved nothing")

    def how_to_run(self, path):
        """The argv prefix that runs one entry point here, or None if this platform cannot.

        None is a real answer and the caller must report it: a `.cmd` on a POSIX machine cannot be
        run, and a test that quietly returned green for it would be worse than no test at all.

        There are now two ways to get None, and they are not the same fact — the platform cannot run
        this kind of file, or no shell here can run any script named this way. The second one prints
        its own account of itself (`usable_bash`), so the caller's message points at that rather than
        blaming the platform for a missing shell.
        """
        name = os.path.basename(path)
        if name.endswith(".cmd"):
            if os.name != "nt":
                return None
            return [os.environ.get("COMSPEC", "cmd.exe"), "/c", path]
        if name.endswith(".ps1"):
            shell = shutil.which("pwsh") or shutil.which("powershell")
            return [shell, "-NoProfile", "-File", path] if shell else None
        shell = usable_bash()
        return [shell, path] if shell else None

    def test_every_entry_point_exists_where_the_one_who_runs_it_will_look(self):
        """Derived, so this cannot pass by describing a tree that has moved on."""
        found = [os.path.relpath(p, PLUGIN).replace("\\", "/") for p in self.entry_points()]
        self.assertIn("skills/taskmd/taskmd.sh", found)
        self.assertIn("skills/taskmd/taskmd.ps1", found)
        self.assertIn("bin/taskmd", found)
        self.assertIn("bin/taskmd.cmd", found)

    def test_no_entry_point_names_a_command_a_flag_or_a_field(self):
        """What 'no logic' means, made checkable: an entry point that knew a command name would
        have to be edited whenever the tool grew one, which is the drift this criterion is about.

        Now over `bin/` too. Both files there are delegates, and a delegate that learned a command
        name would be a second launcher wearing a thin coat."""
        for path in self.entry_points():
            name = os.path.relpath(path, PLUGIN).replace("\\", "/")
            markers = self.COMMENT[os.path.splitext(path)[1]]
            body = "\n".join(ln for ln in cli.read(path).splitlines()
                             if ln.strip() and not ln.strip().lower().startswith(markers))
            for word in sorted(cli.COMMANDS) + ["--root", "tasks_dir", "status"]:
                self.assertNotIn(word, body, "%s mentions %r" % (name, word))

    def test_every_entry_point_produces_what_the_module_produces(self):
        """T-068. The adopter's own command, run — not inspected, and not verified by hand once.

        The environment is **set by this test**. `bin/taskmd` reaches `taskmd.sh` by delegation, so
        it inherited T-061's defect in full and no test saw it; an assertion that borrows the
        runner's environment cannot see the case it is closest to.
        """
        expected = subprocess.run([sys.executable, "-m", "taskmd", "check"], cwd=ROOT,
                                  env=dict(os.environ, PYTHONPATH=PKG),
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        ran = []
        for path in self.entry_points():
            name = os.path.relpath(path, PLUGIN).replace("\\", "/")
            with self.subTest(entry=name):
                argv = self.how_to_run(path)
                if argv is None:
                    self.skipTest("nothing here can run %s; if it is a shell script, the 'shell:' "
                                  "line above says which candidates were tried" % name)
                got = subprocess.run(argv + ["check"], cwd=ROOT,
                                     env=dict(os.environ, PYTHONPATH="relative/dir"),
                                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
                self.assertEqual(expected.returncode, got.returncode,
                                 "%s exited %d: %s" % (name, got.returncode, got.stdout))
                self.assertEqual(expected.stdout.strip(), got.stdout.strip(), name)
                ran.append(name)
        self.assertTrue(ran, "no entry point was runnable here; this test proved nothing")

    def test_every_entry_point_says_which_version_and_which_copy_answered(self):
        """T-277. From a folder that is no project, because that is where somebody asks."""
        with open(os.path.join(PLUGIN, ".claude-plugin", "plugin.json"), encoding="utf-8") as handle:
            number = json.load(handle)["version"]
        elsewhere = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, elsewhere)
        ran = []
        for path in self.entry_points():
            argv = self.how_to_run(path)
            if argv is None:
                continue
            got = subprocess.run(argv + ["--version"], cwd=elsewhere, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            said = got.stdout.decode("utf-8", "replace").strip()
            self.assertEqual(0, got.returncode, said)
            self.assertTrue(said.startswith("taskmd %s  " % number), said)
            self.assertTrue(os.path.samefile(PKG, said.split("  ", 1)[1]), said)
            ran.append(path)
        self.assertTrue(ran, "no entry point was runnable here; this test proved nothing")

    def test_the_shell_launcher_produces_what_the_module_produces(self):
        shell = usable_bash()
        if not shell:
            self.skipTest("no bash here that can run a script named this way; "
                          "the PowerShell launcher covers the same claim")
        # `-m taskmd` needs the package on the path; the launcher sets that for itself, which is
        # the whole of what it does. Both run from ROOT, so both discover the same project.
        env = dict(os.environ, PYTHONPATH=PKG)
        direct = subprocess.run([sys.executable, "-m", "taskmd", "check"], cwd=ROOT, env=env,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        viash = subprocess.run([shell, "plugin/skills/taskmd/taskmd.sh", "check"], cwd=ROOT,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        self.assertEqual(direct.stdout, viash.stdout)
        self.assertEqual(direct.returncode, viash.returncode)

    # A drive-lettered value, assembled rather than written out. The pre-publish leak check in
    # CLAUDE.md matches exactly this shape, and a literal here would be indistinguishable from a
    # real machine path that leaked into the tree. Fabricated, and it deliberately does not exist.
    DRIVE_PATH = "C:" + "\\" + "opt" + "\\" + "lib"

    #: The three shapes an adopter's environment may already hold. The first two are what broke
    #: taskmd.sh: it appended them to its own POSIX path with a hardcoded ':', and the Windows
    #: shell layer then declined to rewrite the variable at all, so Python got a string it could
    #: not read and reported taskmd missing. The third always worked and is kept as the control.
    HOSTILE = ("relative/dir", DRIVE_PATH, "/tmp/nowhere")

    def available_launchers(self):
        """Every launcher this machine can actually run, as (label, argv-prefix)."""
        found = []
        shell = usable_bash()
        if shell:
            found.append(("taskmd.sh", [shell, os.path.join(PKG, "taskmd.sh")]))
        for shell in ("pwsh", "powershell"):
            if shutil.which(shell):
                found.append(("taskmd.ps1",
                              [shell, "-NoProfile", "-File", os.path.join(PKG, "taskmd.ps1")]))
                break
        return found

    def test_a_launcher_ignores_whatever_pythonpath_the_caller_already_has(self):
        """T-061. The environment is **set by this test**, never inherited.

        That is the whole point, and it is why the defect this closes stayed invisible: the sibling
        test above runs the launcher under whatever the runner happens to have, so on a machine
        with no PYTHONPATH it passed while the launcher was broken for everyone who had one — which
        is to say, for a Python developer, the likeliest adopter. An assertion that inherits the
        environment cannot see the case it is closest to.
        """
        launchers = self.available_launchers()
        if not launchers:
            self.skipTest("neither bash nor PowerShell on this machine")
        for label, argv in launchers:
            for value in self.HOSTILE:
                env = dict(os.environ, PYTHONPATH=value)
                run = subprocess.run(argv + ["check"], cwd=ROOT, env=env,
                                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
                where = "%s with PYTHONPATH=%r" % (label, value)
                self.assertEqual(0, run.returncode,
                                 "%s exited %d: %s" % (where, run.returncode, run.stdout))
                self.assertTrue(run.stdout.startswith(b"OK -"), "%s: %s" % (where, run.stdout))

    def test_no_entry_point_reports_on_the_windows_folder(self):
        """T-288, with the real folder and the real cmd. The network folder is the reported case, and it
        is tried where this machine offers its own disk as one."""
        if os.name != "nt":
            self.skipTest("only cmd goes to the Windows folder by itself")
        base = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, base)
        cli.write(os.path.join(base, "tasks", "T-001-x.md"), "---\nid: T-001\ntitle: X\nstatus: proposed\n"
                                                            "parent: T-999\n---\n")
        drive, rest = os.path.splitdrive(os.path.realpath(base))
        network = os.sep * 2 + os.path.join("localhost", drive[0] + "$") + rest
        places = [os.environ["SystemRoot"], os.path.join(os.environ["SystemRoot"], "System32")]
        places += [network] if os.path.isdir(network) else []
        for path in self.entry_points():
            argv = self.how_to_run(path)
            if argv is None:
                continue
            for place in places:
                with self.subTest(entry=os.path.basename(path), place=place):
                    got = subprocess.run(argv + ["check"], cwd=place, stdout=subprocess.PIPE,
                                         stderr=subprocess.STDOUT)
                    said = got.stdout.decode("utf-8", "replace")
                    self.assertNotEqual(0, got.returncode, said)
                    self.assertNotIn("OK - ", said)
                    self.assertIn("DANGLING" if place == network and "T-001" in said else "network folder", said)
        named = subprocess.run(self.how_to_run(os.path.join(PLUGIN, "bin", "taskmd.cmd")) +
                               ["check", "--root", base], cwd=places[-1], stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT).stdout.decode("utf-8", "replace")
        self.assertIn("DANGLING", named, "the way out that the message names")

    #: Where `SKILL.md` writes the folder it lies in. The reader puts the real path there.
    THIS_FOLDER = "<this folder>"

    def documented_windows_commands(self):
        """Every command the two documents give for Windows, as (document, command), **read out of them**.

        Two shapes: a block fenced as PowerShell, which is run whole, and a code span that names the
        skill's own folder with a backslash. A written list would stay green on the day a document changes,
        which is the day this is for.
        """
        found = []
        for path in (os.path.join(ROOT, "docs", "INSTALL.md"), os.path.join(PKG, "SKILL.md")):
            text = cli.read(path)
            commands = re.findall(r"^```powershell\n(.*?)^```", text, re.M | re.S)
            spans = re.findall(r"`([^`\n]+)`", re.sub(r"^```.*?^```", "", text, flags=re.M | re.S))
            commands += [span for span in spans if self.THIS_FOLDER + "\\" in span]
            self.assertTrue(commands, "%s gives no command for Windows that this can find" % path)
            found += [(os.path.basename(path), command.strip()) for command in commands]
        return found

    def test_every_documented_windows_command_runs_under_the_default_script_policy(self):
        """T-281. `Restricted` is what Windows has until somebody changes it, and it refuses every script
        file. A machine used for development has usually been changed, so the documents were wrong on every
        other one and nothing here could see it.

        Run word for word, from a home folder with a space in its name. In 5.1 and in 7, because they
        differ: 5.1 passes a `~` in an argument on as it is, and 7 replaces it.
        """
        documented = self.documented_windows_commands()
        shells = [name for name in ("powershell", "pwsh") if shutil.which(name)]
        if os.name != "nt" or not shells:
            self.skipTest("the script policy exists only on Windows")

        base = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, base)
        for shell in shells:
            # Empty, as a new reader has it: the first command of the install page makes the `tasks` folder that
            # the ones after it need.
            project = os.path.join(base, "project of " + shell)
            os.makedirs(project)
            home = os.path.join(base, "home of " + shell)
            skill = os.path.join(home, ".claude", "skills", "taskmd")
            shutil.copytree(PKG, skill, ignore=shutil.ignore_patterns("__pycache__"))
            drive, rest = os.path.splitdrive(home)
            env = dict(os.environ, USERPROFILE=home, HOMEDRIVE=drive, HOMEPATH=rest)

            def run(command):
                got = subprocess.run([shell, "-NoProfile", "-ExecutionPolicy", "Restricted", "-Command",
                                      command + "\nexit $LASTEXITCODE"], cwd=project, env=env,
                                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
                return got.returncode, got.stdout.decode("utf-8", "replace")

            # First the thing the policy must refuse. If it runs, the policy is not in force here, and
            # every command below would pass whatever the documents say.
            _, said = run('& "%s" check' % os.path.join(skill, "taskmd.ps1"))
            self.assertNotIn("OK - ", said, "%s ran a script file, so this test proves nothing" % shell)

            for document, command in documented:
                typed = re.sub(re.escape(self.THIS_FOLDER) + r"(\S*)",
                               lambda m: '"%s%s"' % (skill, m.group(1)), command).replace("<command>", "check")
                with self.subTest(shell=shell, document=document, command=command):
                    code, said = run(typed)
                    self.assertEqual(0, code, said)
                    self.assertIn("OK - ", said)

    def test_every_posix_shell_script_is_recorded_executable(self):
        """T-056. A shell script has no `python -m` equivalent: a `#!/bin/sh` file exists to be run
        by path, so a clone must receive it with the bit set. The Python files in this tree also
        carry shebangs and are all documented to run *through* the interpreter, which is why the
        subject is derived from the shebang rather than from a list someone maintains.

        Read out of git's index, never the filesystem. `core.fileMode` is false on Windows, so the
        working tree's bits are not what a clone receives — and Windows is where this defect is
        invisible and would therefore recur."""
        listing = subprocess.run(["git", "ls-files", "-s", "-z"], cwd=ROOT,
                                 stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        if listing.returncode != 0:
            self.skipTest("not a git work tree; the recorded mode is what this asserts")
        offenders = []
        for entry in listing.stdout.split(b"\0"):
            if not entry:
                continue
            meta, _, path = entry.partition(b"\t")
            mode = meta.split(b" ")[0].decode()
            name = path.decode("utf-8")
            try:
                with open(os.path.join(ROOT, name), "rb") as handle:
                    shebang = handle.readline().decode("utf-8", "replace").strip()
            except OSError:
                continue
            if not shebang.startswith("#!"):
                continue
            words = re.split(r"[\s/]+", shebang[2:])
            if not any(word in ("sh", "bash", "dash", "zsh", "ksh") for word in words):
                continue
            if mode != "100755":
                offenders.append("%s is recorded %s" % (name, mode))
        self.assertEqual([], offenders)


if __name__ == "__main__":
    unittest.main(verbosity=2)
