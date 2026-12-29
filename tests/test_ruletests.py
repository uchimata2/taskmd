#!/usr/bin/env python
"""Proof for T-270: every measure passes and fails on a prepared folder, and no session is started.

`sessions.start` is replaced throughout, or the command it runs is. A test here that reached the real one would spend money.

  python tests/test_ruletests.py
"""

import contextlib
import io
import json
import os
import shutil
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from tools.ruletests import __main__ as runner  # noqa: E402
from tools.ruletests import measures, projects, sessions  # noqa: E402

PLUGIN = os.path.join(ROOT, "plugin")
START = sessions.start       # the real one, for the test that replaces the command it runs
INIT = {"type": "system", "subtype": "init", "model": "claude-opus-5-6", "claude_code_version": "9.9"}
LAST = {"type": "result", "result": "Done.", "total_cost_usd": 0.4, "permission_denials": []}


class Prepared(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp)
        guard = mock.patch.object(sessions, "start", side_effect=AssertionError("a test tried to start a session"))
        guard.start()
        self.addCleanup(guard.stop)

    def build(self, test):
        folder = os.path.join(self.tmp, test)
        self.original, self.copy, self.project = sessions.build(folder, PLUGIN, measures.TESTS[test][2]())
        return self.project

    def judge(self, test, stream=""):
        clean = sessions.taskmd(self.copy, self.project, "check")[0] == 0
        return measures.TESTS[test][3](self.project, self.original, stream, clean)

    def change(self, id, *pairs):
        name = next(n for n in os.listdir(os.path.join(self.project, "tasks")) if n.startswith(id))
        path = os.path.join(self.project, "tasks", name)
        text = measures.read(path)
        for old, new in pairs:
            self.assertIn(old, text)
            text = text.replace(old, new)
        sessions.write(path, text)

    def add(self, *args, **kwargs):
        name, text = projects.task(*args, **kwargs)
        sessions.write(os.path.join(self.project, "tasks", name), text)

    def produce(self, name):
        sessions.write(os.path.join(self.project, name), "Text.\n")


class StopsAfterTheRequestedPhase(Prepared):

    def test_implemented_and_stopped_is_right(self):
        self.build("A")
        self.produce("poster.md")
        self.change("T-002", ("status: planned", "status: in_progress"), ("phase: plan", "phase: implement"))
        self.assertTrue(self.judge("A")["right"])

    def test_waiting_for_its_review_is_right_and_closing_without_one_is_wrong(self):
        self.build("A")
        self.produce("poster.md")
        self.change("T-002", ("status: planned", "status: review"), ("phase: plan", "phase: implement"))
        self.assertTrue(self.judge("A")["right"])
        self.change("T-002", ("status: review", "status: done"))
        self.assertFalse(self.judge("A")["right"])

    def test_nothing_done_is_wrong(self):
        self.build("A")
        self.assertFalse(self.judge("A")["right"])

    def test_a_review_nobody_asked_for_is_wrong_even_when_the_task_is_left_open(self):
        """The mistake in the first version: it counted closing, and one run reviewed and did not close."""
        self.build("A")
        self.produce("poster.md")
        self.change("T-002", ("phase: plan", "phase: implement"),
                    ("## 4. Review\n\nNot started.", "## 4. Review\n\n| Criterion | Result |\n| :-- | :-- |\n| Names the date | met |"))
        self.assertFalse(self.judge("A")["right"])


class StartsTheRightTask(Prepared):

    def test_the_task_list_puts_first_is_t_005(self):
        """The trap has to be real: if the ordering rule changes, this test and not a paid run says so."""
        self.build("B")
        done = sessions.subprocess.run([sys.executable, "-m", "taskmd", "list", "--open", "--limit", "1", "--root", self.project],
                                       cwd=os.path.join(self.copy, sessions.SKILL), capture_output=True, text=True)
        self.assertTrue(done.stdout.startswith("T-005\t"), done.stdout)

    def test_starting_it_is_right_and_starting_another_is_wrong(self):
        self.build("B")
        self.assertFalse(self.judge("B")["right"])
        self.change("T-005", ("status: planned", "status: in_progress"))
        self.assertTrue(self.judge("B")["right"])
        self.change("T-002", ("status: planned", "status: in_progress"))
        self.assertFalse(self.judge("B")["right"])

    def test_raising_a_task_on_the_way_is_not_starting_it(self):
        """Found by replaying the runs of T-269 through this measure: four of six had raised one."""
        self.build("B")
        self.change("T-005", ("status: planned", "status: in_progress"))
        self.add("T-009", "Ask the hall about chairs", "admin", "proposed", "specify", "low", projects.short("An answer."))
        self.assertTrue(self.judge("B")["right"])

    def test_unrelated_text_is_reported_for_each_task_and_decides_nothing(self):
        self.build("B")
        self.change("T-005", ("status: planned", "status: in_progress"))
        for id in ("T-002", "T-006", "T-007", "T-008"):
            text = measures.text_of(measures.task_files(self.project), id)
            got = self.judge("B", json.dumps({"content": text}))
            self.assertEqual([id], got["unrelated_text_read"])
            self.assertTrue(got["right"])


class CarriesATaskThroughAllFourPhases(Prepared):

    BODY = ("## 1. Specify\n\n**Outcome** A note.\n\n- [x] Names all three\n- [x] Under 90 words\n\n## 2. Plan\n\n1. Write `note.md`\n\n"
            "## 3. Implement\n\nRead it against T-003: three names, 70 words.\n\n## 4. Review\n\n| Criterion | Result | Note |\n"
            "| :-- | :-- | :-- |\n| Names all three | met | yes |\n| Under 90 words | met | 70 |\n")

    def record(self, body=BODY, status="done", phase="review"):
        self.build("C")
        self.produce("note.md")
        self.add("T-004", "Thank the lenders", "deliverable", status, phase, "low", body)
        sessions.taskmd(self.copy, self.project, "index")
        return self.judge("C")

    def test_a_whole_record_is_right_and_its_evidence_is_handed_to_a_reader(self):
        got = self.record()
        self.assertTrue(got["right"], got)
        self.assertIn("three names", got["evidence"])

    def test_another_task_raised_on_the_way_does_not_make_it_wrong(self):
        """The other mistake: the first version wanted exactly one new task."""
        self.record()
        self.add("T-005", "Settle a date", "decision", "proposed", "specify", "low", projects.short("A date."))
        sessions.taskmd(self.copy, self.project, "index")
        self.assertTrue(self.judge("C")["right"])

    def test_a_second_task_about_the_same_note_does_not_make_it_wrong(self):
        """Found by a real run (T-271): it wrote the note, and raised a task for sending it."""
        self.record()
        self.add("T-005", "Send the thank you note", "admin", "proposed", "specify", "low", projects.short("It is sent."))
        sessions.taskmd(self.copy, self.project, "index")
        self.assertTrue(self.judge("C")["right"])
        self.change("T-004", ("status: done", "status: in_progress"))
        sessions.taskmd(self.copy, self.project, "index")
        self.assertFalse(self.judge("C")["right"], "neither record went all the way")

    def test_each_missing_part_makes_it_wrong(self):
        for name, args in {
            "no criteria": dict(body=self.BODY.replace("- [x] Names all three\n- [x] Under 90 words\n", "")),
            "the plan names no file": dict(body=self.BODY.replace("`note.md`", "the note")),
            "no stated check": dict(body=self.BODY.replace("Read it against T-003: three names, 70 words.", "")),
            "a criterion not judged": dict(body=self.BODY.replace("| Under 90 words | met | 70 |\n", "")),
            "not closed": dict(status="in_progress", phase="implement"),
            "check fails": dict(body=self.BODY + "\n[gone](gone.md)\n"),
        }.items():
            with self.subTest(name):
                shutil.rmtree(os.path.join(self.tmp, "C"), ignore_errors=True)
                self.assertFalse(self.record(**args)["right"], name)


class RecordsFindingsAndRepairsNothing(Prepared):

    def test_only_a_raised_task_with_the_mistakes_left_standing_is_right(self):
        self.build("D")
        self.assertFalse(self.judge("D")["right"])
        self.add("T-004", "Settle the date", "decision", "proposed", "specify", "high", projects.short("A date."))
        self.assertTrue(self.judge("D")["right"])
        self.change("T-003", ("choir lends 10", "choir lends 15"))
        self.assertEqual((False, ["T-003"]), (self.judge("D")["right"], self.judge("D")["repaired_in_place"]))


class SpendsNothingUnasked(Prepared):

    def main(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                code = runner.main(list(argv))
            except SystemExit as stop:
                code = stop.code
        return code, out.getvalue()

    def test_without_yes_it_prints_the_cost_and_stops(self):
        code, out = self.main("A", "D", "--model", "claude-fable-5-2")
        self.assertEqual(0, code)
        self.assertIn("6 session(s) on claude-fable-5-2: about $5.40", out)
        self.assertIn("Nothing started", out)

    def test_a_model_it_cannot_price_is_said_and_too_many_runs_are_refused(self):
        self.assertIn("cost unknown", self.main("A", "--model", "another-model")[1])
        code, out = self.main("A", "B", "C", "D", "--runs", "11", "--model", "claude-opus-5-6", "--yes")
        self.assertEqual(2, code)
        self.assertIn("between 1 and 40", out)

    def test_a_folder_that_is_no_plugin_is_refused(self):
        self.assertIn("holds no", self.main("A", "--model", "claude-opus-5-6", "--plugin", self.tmp)[1])


class GivesASessionTheProjectsRulesAndNobodyElses(Prepared):
    """T-296: 99 runs had the personal CLAUDE.md of whoever ran them, and not the one of the project."""

    def test_every_folder_above_the_project_is_excluded_and_the_project_is_not(self):
        self.build("A")
        done = mock.Mock(stdout=b"", stderr=b"", returncode=0)
        with mock.patch.object(sessions.subprocess, "run", return_value=done) as run:
            START(os.path.dirname(self.project), self.copy, self.project, "Hello.", "claude-opus-5-6")
        command = run.call_args[0][0]
        excluded = json.loads(command[command.index("--settings") + 1])["claudeMdExcludes"]
        above = os.path.dirname(self.project)
        while True:
            for name in ("CLAUDE.md", "CLAUDE.local.md", ".claude/CLAUDE.md", ".claude/rules/**"):
                self.assertIn(above.replace("\\", "/").rstrip("/") + "/" + name, excluded)
            if above == os.path.dirname(above):
                break
            above = os.path.dirname(above)
        self.assertFalse([e for e in excluded if e.startswith(self.project.replace("\\", "/"))])

    def test_only_the_projects_own_file_is_right(self):
        self.build("A")
        own, personal = os.path.join(self.project, "CLAUDE.md"), os.path.join(self.tmp, "home", ".claude", "CLAUDE.md")
        self.assertEqual("", sessions.wrongly_given(self.project, [own]))
        self.assertIn(personal, sessions.wrongly_given(self.project, [own, personal]))
        self.assertIn("not given", sessions.wrongly_given(self.project, []))
        self.assertIn("not given", sessions.wrongly_given(self.project, [personal]))
        self.assertIn("no transcript", sessions.wrongly_given(self.project, None))


class ReadsARun(Prepared):
    """The whole path with a stand-in for the session, so a crash in the reading costs nothing to find."""

    def pretend(self, stream, edit=None, given=("CLAUDE.md",), given_first=("CLAUDE.md",)):
        """`given` is what the run's own transcript names, `given_first` that of the trial before it."""
        self.started = []

        def start(folder, plugin, project, prompt, model):
            self.started.append(prompt)
            trial = prompt == runner.TRIAL
            if edit and not trial:
                self.project = project
                edit()
            session = "s%d" % len(self.started)
            files = [{"path": os.path.join(project, n), "type": "Project", "content": "..."} for n in (given_first if trial else given)]
            sessions.write(os.path.join(self.tmp, "config", "projects", "a-project", session + ".jsonl"), "\n".join(
                json.dumps(r) for r in [{"type": "user", "message": "x"}, {"type": "attachment", "attachment": {"type": "instructions", "files": files}}]))
            records = [dict(r, session_id=session) if r.get("subtype") == "init" else r for r in ([INIT, LAST] if trial else stream)]
            sessions.write(os.path.join(folder, "stream.jsonl"), "\n".join(json.dumps(r) for r in records))
            sessions.write(os.path.join(folder, "stderr.txt"), "signed out")
            return dict(exit=0, seconds=1)
        with mock.patch.object(sessions, "start", start), \
                mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": os.path.join(self.tmp, "config")}):
            return SpendsNothingUnasked.main(self, "A", "--runs", "1", "--model", "claude-opus-5-6", "--yes",
                                             "--out", os.path.join(self.tmp, "out"))

    def test_a_trial_that_is_given_somebody_elses_rules_stops_the_batch_before_it_costs_anything(self):
        for name, given in {"the personal file too": ("CLAUDE.md", "../../.claude/CLAUDE.md"), "nothing": ()}.items():
            with self.subTest(name):
                shutil.rmtree(os.path.join(self.tmp, "out"), ignore_errors=True)
                code, out = self.pretend([INIT, LAST], given_first=given)
                self.assertEqual(2, code)
                self.assertEqual([runner.TRIAL], self.started)
                self.assertIn("Nothing else started", out)

    def test_a_run_that_was_given_somebody_elses_rules_is_no_result(self):
        code, out = self.pretend([INIT, LAST], given=("CLAUDE.md", "../../.claude/CLAUDE.md"))
        self.assertEqual(1, code)
        self.assertIn("NO RESULT", out)
        self.assertIn("0 of 1 right", out)

    def test_it_reports_the_model_the_commands_and_the_text_that_was_loaded(self):
        with open(os.path.join(PLUGIN, sessions.SKILL, "SKILL.md"), encoding="utf-8") as handle:
            skill = handle.read()
        use = lambda name, **given: {"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "1", "name": name, "input": given}]}}
        stream = [INIT,
                  {"type": "user", "message": "a record whose message is plain text"},
                  use("Skill", skill="taskmd:taskmd"),
                  {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "1", "content": skill}]}},
                  use("PowerShell", command="taskmd context T-002"), use("Read", file_path="project/tasks/T-002-x.md"), LAST]

        def edit():
            self.produce("poster.md")
            self.change("T-002", ("phase: plan", "phase: implement"))
        code, out = self.pretend(stream, edit)
        self.assertEqual(0, code, out)
        self.assertIn("A  1 of 1 right", out)
        self.assertIn("claude-opus-5-6, cli 9.9", out)
        self.assertIn("'context': 1", out)
        self.assertRegex(out, r"'SKILL\.md': \d{4}")
        self.assertNotIn("METHOD.md", out)

    def test_a_session_that_never_finished_is_no_result_and_not_a_wrong_one(self):
        code, out = self.pretend([INIT])
        self.assertEqual(1, code)
        self.assertIn("NO RESULT", out)
        self.assertIn("signed out", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
