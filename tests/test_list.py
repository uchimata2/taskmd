#!/usr/bin/env python
"""Proof for T-022: the fourth command, and the ordering rule shown to matter.

The ordering tests are the point. "Highest value, lowest effort, dependencies first" has two
readings, and the cheap one is wrong in a way that only shows on a case where the two disagree —
so `tests/fixtures/ordering/` is built precisely so they do, and the test asserts the reading the
owner chose rather than whichever one the code happens to implement.

  python tests/test_list.py
"""

import io
import json
import os
import re
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(ROOT, "plugin", "skills", "taskmd")   # where the taskmd package lives (T-083)
sys.path.insert(0, PKG)

from taskmd import cli  # noqa: E402

FIXTURES = os.path.join(ROOT, "tests", "fixtures")


def run(*argv):
    buffer = io.StringIO()
    stdout, sys.stdout = sys.stdout, buffer
    try:
        code = cli.main(list(argv))
    finally:
        sys.stdout = stdout
    return code, buffer.getvalue()


def ids(out):
    """The first tab-separated field of every line — the ids, in the order printed."""
    return [line.split("\t")[0] for line in out.splitlines() if line.strip()]


class OrdersByTheRule(unittest.TestCase):
    """`tests/fixtures/ordering/` — four tasks built so the two readings disagree.

    T-001  low / xs, blocks T-002      T-003  high / s
    T-002  critical / l, blocked       T-004  no estimates at all
    """

    FIXTURE = os.path.join(FIXTURES, "ordering")

    def test_a_cheap_blocker_is_pulled_ahead_by_what_it_releases(self):
        code, out = run("list", "--root", self.FIXTURE)
        self.assertEqual(code, 0, out)
        self.assertEqual(ids(out)[0], "T-001",
                         "T-001 is the cheapest, least valuable task in the project; it comes "
                         "first only because it releases T-002. Got:\n" + out)

    def test_the_plain_reading_would_have_answered_differently(self):
        """The guard on the test above: if effective value were dropped and each task ranked on
        its own, T-003 would lead. A change that silently reverts the rule fails here."""
        code, out = run("list", "--root", self.FIXTURE)
        self.assertNotEqual(ids(out)[0], "T-003", out)

    def test_blocked_tasks_are_listed_but_sort_last(self):
        code, out = run("list", "--root", self.FIXTURE)
        self.assertIn("T-002", out, "a blocked task must still be listed")
        self.assertEqual(ids(out)[-1], "T-002", out)

    def test_a_task_with_no_estimates_is_still_listed(self):
        code, out = run("list", "--root", self.FIXTURE)
        order = ids(out)
        self.assertIn("T-004", order)
        self.assertGreater(order.index("T-004"), order.index("T-003"),
                           "an unestimated task sorts after estimated ones, not before")

    def test_the_whole_order_is_the_documented_one(self):
        code, out = run("list", "--root", self.FIXTURE)
        self.assertEqual(ids(out), ["T-001", "T-003", "T-004", "T-002"], out)

    def test_limit_one_is_the_next_task(self):
        code, out = run("list", "--limit", "1", "--root", self.FIXTURE)
        self.assertEqual(code, 0, out)
        self.assertEqual(ids(out), ["T-001"], out)

    def test_the_answer_is_reproducible(self):
        first = run("list", "--root", self.FIXTURE)[1]
        second = run("list", "--root", self.FIXTURE)[1]
        self.assertEqual(first, second)


class MarksWhatCannotBeStarted(unittest.TestCase):
    """T-102 — the sort key `order` already computes, printed instead of discarded.

    Blocked-last says a boundary exists without saying where it falls, and `list --open` is the
    view that answers *what do I work on next*. The project that reported this checked by hand and
    then had to write the answer into a handoff so the next session would not start a task that
    cannot move.

    The shape rules are `## Ordering` in the schema config; these tests assert them, and in
    particular that the title stays the last field for anyone who cuts it.
    """

    FIXTURE = os.path.join(FIXTURES, "ordering")
    UNBLOCKED = os.path.join(FIXTURES, "label-shaped-value")    # and no parent with an open child

    def cells(self, out):
        return [line.split("\t") for line in out.splitlines() if line.strip()]

    def titles(self, root):
        return dict((t["id"], t["title"]) for t in json.loads(run("list", "--json",
                                                                  "--root", root)[1]))

    def test_the_blocked_row_says_so(self):
        code, out = run("list", "--root", self.FIXTURE)
        self.assertEqual(code, 0, out)
        self.assertEqual(dict((c[0], c[-1]) for c in self.cells(out))["T-002"], "blocked", out)

    def test_every_startable_row_says_it_is_not(self):
        code, out = run("list", "--root", self.FIXTURE)
        marks = dict((c[0], c[-1]) for c in self.cells(out))
        for tid in ("T-001", "T-003", "T-004"):
            self.assertEqual(marks[tid], "-", out)

    def test_the_title_is_still_the_field_before_it(self):
        """Appending after the title is what keeps this a non-breaking change: every field a
        caller already cuts stays where it was."""
        code, out = run("list", "--root", self.FIXTURE)
        titles = self.titles(self.FIXTURE)
        for row in self.cells(out):
            self.assertEqual(row[-2], titles[row[0]], out)

    def test_limit_one_has_the_same_shape(self):
        """Project-wide rather than per-call — `--limit 1` must not drop the column because the
        single row it returned happens to be startable."""
        code, out = run("list", "--limit", "1", "--root", self.FIXTURE)
        self.assertEqual(self.cells(out)[0][-1], "-", out)

    def test_a_project_with_nothing_blocked_is_unchanged(self):
        """The omit-when-unused rule under `## Views`: no blocked task, no column, so the title
        is last exactly as it was before this existed."""
        self.assertFalse(any(t["blocked"] or t["child_open"] for t in
                             json.loads(run("list", "--json", "--root", self.UNBLOCKED)[1])),
                         "this fixture is only useful while nothing in it is marked")
        code, out = run("list", "--root", self.UNBLOCKED)
        self.assertEqual(code, 0, out)
        titles = self.titles(self.UNBLOCKED)
        for row in self.cells(out):
            self.assertEqual(row[-1], titles[row[0]], out)

    def test_the_mark_is_derived_and_not_the_status_column_echoed(self):
        """The reported case exactly: the task that could not be started was `proposed`.

        `is_blocked` is an open dependency and never a status value, so a project whose blocked
        task is marked anything at all must still see it. In `ordering/` the two coincide, which
        would let a wrong implementation pass every test above.
        """
        temp = tempfile.mkdtemp()
        try:
            for name in os.listdir(self.FIXTURE):
                s, d = os.path.join(self.FIXTURE, name), os.path.join(temp, name)
                shutil.copytree(s, d) if os.path.isdir(s) else shutil.copy2(s, d)
            held = [os.path.join(temp, "tasks", n) for n in os.listdir(os.path.join(temp, "tasks"))
                    if n.startswith("T-002")][0]
            with open(held, encoding="utf-8") as fh:
                text = fh.read()
            with open(held, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text.replace("status: blocked", "status: proposed", 1))

            code, out = run("list", "--root", temp)
            self.assertEqual(code, 0, out)
            row = [c for c in self.cells(out) if c[0] == "T-002"][0]
            self.assertNotIn("blocked", row[1:-1],
                             "the fixture must no longer say blocked in any field but the mark")
            self.assertEqual(row[-1], "blocked", out)
        finally:
            shutil.rmtree(temp, ignore_errors=True)

    def test_json_carries_it_whatever_the_project_looks_like(self):
        """The contract surface does not omit — a caller should not have to know what the
        project looks like today."""
        for task in json.loads(run("list", "--json", "--root", self.UNBLOCKED)[1]):
            self.assertIn("blocked", task)


class WithInventedTasks(object):
    """A project of `TASKS`, as {id: (value, status, one more line of front-matter)}."""

    TASKS = {}

    def project(self, **changed):
        root = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, root)
        os.mkdir(os.path.join(root, "tasks"))
        for tid, (value, status, link) in dict(self.TASKS, **dict((k.replace("_", "-"), v)
                                                                  for k, v in changed.items())).items():
            with open(os.path.join(root, "tasks", tid + "-x.md"), "w", encoding="utf-8", newline="\n") as fh:
                fh.write("---\nid: %s\ntitle: Task %s\nstatus: %s\nbusiness_value: %s\n%s\n---\n"
                         % (tid, tid, status, value, link))
        return root

    def rows(self, root, *argv):
        code, out = run("list", "--open", "--root", root, *argv)
        self.assertEqual(code, 0, out)
        return [(line.split("\t")[0], line.split("\t")[-1]) for line in out.splitlines()]

class AParentComesAfterWhatCanBeStarted(WithInventedTasks, unittest.TestCase):
    """T-284, finding TM-10. The most valuable task of a project is often the umbrella, and it was offered
    as the next one while its children were all there was to do."""

    TASKS = {"T-001": ("critical", "in_progress", ""), "T-002": ("low", "proposed", "parent: T-001"),
             "T-003": ("medium", "proposed", ""), "T-004": ("critical", "proposed", "blocked_by: [T-003]"),
             "T-005": ("critical", "done", "")}


    def test_it_comes_after_every_task_that_can_be_started_and_before_the_blocked_ones(self):
        root = self.project()
        self.assertEqual([("T-003", "-"), ("T-002", "-"), ("T-001", "child open"), ("T-004", "blocked")],
                         self.rows(root))
        self.assertEqual("T-003", self.rows(root, "--limit", "1")[0][0])

    def test_a_parent_whose_children_are_closed_is_an_ordinary_task_again(self):
        root = self.project(T_002=("low", "done", "parent: T-001"))
        self.assertEqual(("T-001", "-"), self.rows(root)[0])

    def test_a_parent_that_is_blocked_as_well_is_called_blocked(self):
        root = self.project(T_001=("critical", "proposed", "blocked_by: [T-003]"))
        self.assertIn(("T-001", "blocked"), self.rows(root))

    def test_the_mark_is_there_where_nothing_is_blocked(self):
        root = self.project(T_004=("critical", "done", ""))
        self.assertEqual(("T-001", "child open"), self.rows(root)[-1])

    def test_a_closed_parent_waits_for_nothing(self):
        """That state is a problem of its own, and `check` reports it."""
        root = self.project(T_001=("critical", "done", ""))
        code, out = run("list", "--closed", "--root", root)
        self.assertNotIn("child open", out)

    def test_it_reads_the_projects_own_names_for_the_link(self):
        code, out = run("list", "--root", os.path.join(FIXTURES, "alt-project"))
        self.assertEqual({"ISSUE-0003": "child open", "ISSUE-0002": "-", "ISSUE-0001": "-"},
                         dict((line.split("\t")[0], line.split("\t")[-1]) for line in out.splitlines()))

    def test_json_says_both(self):
        root = self.project()
        said = dict((r["id"], (r["blocked"], r["child_open"]))
                    for r in json.loads(run("list", "--json", "--root", root)[1]))
        self.assertEqual({"T-001": (False, True), "T-002": (False, False), "T-003": (False, False),
                          "T-004": (True, False), "T-005": (False, False)}, said)


class AFinishedTaskHoldsNothingUpAndWaitsForNothing(WithInventedTasks, unittest.TestCase):
    """Findings TM-42 (T-286) and line 19 of T-289. The settings say that a task counts as much as the best
    one *it holds up*, and that the last column says why a task cannot be finished yet."""

    TASKS = {"T-001": ("low", "proposed", ""), "T-002": ("high", "proposed", ""),
             "T-003": ("critical", "done", "blocked_by: [T-001]")}

    def test_it_lends_its_value_to_nobody(self):
        self.assertEqual(["T-002", "T-001"], [tid for tid, _ in self.rows(self.project())])

    def test_the_same_task_lends_it_while_it_is_open(self):
        root = self.project(T_003=("critical", "proposed", "blocked_by: [T-001]"))
        self.assertEqual(["T-001", "T-002", "T-003"], [tid for tid, _ in self.rows(root)])

    def test_it_borrows_from_nobody_either(self):
        root = self.project(T_001=("low", "done", ""), T_002=("high", "done", ""),
                            T_003=("critical", "proposed", "blocked_by: [T-001]"))
        self.assertEqual(["T-002", "T-001"], ids(run("list", "--closed", "--root", root)[1]))

    def test_it_is_not_marked_and_makes_no_column(self):
        code, out = run("list", "--root", self.project())
        self.assertEqual({"Task T-001", "Task T-002", "Task T-003"},
                         set(line.split("\t")[-1] for line in out.splitlines()), out)

    def test_json_agrees(self):
        rows = json.loads(run("list", "--closed", "--json", "--root", self.project())[1])
        self.assertEqual([("T-003", False, False)], [(r["id"], r["blocked"], r["child_open"]) for r in rows])


class WorksWithoutEstimates(unittest.TestCase):
    """Both keys `none`: the tool must still list, and must not invent a ranking."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        src = os.path.join(FIXTURES, "ordering")
        for name in os.listdir(src):
            s, d = os.path.join(src, name), os.path.join(self.dir, name)
            shutil.copytree(s, d) if os.path.isdir(s) else shutil.copy2(s, d)
        config = os.path.join(self.dir, ".taskmd", "config.md")
        with open(config, encoding="utf-8") as fh:
            text = fh.read()
        text = text.replace("value_field: business_value", "value_field: none")
        text = text.replace("effort_field: effort", "effort_field: none")
        with open(config, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def test_ordering_degrades_to_blocked_last_then_id(self):
        code, out = run("list", "--root", self.dir)
        self.assertEqual(code, 0, out)
        self.assertEqual(ids(out), ["T-001", "T-003", "T-004", "T-002"], out)

    def test_no_error_is_raised(self):
        code, out = run("check", "--root", self.dir)
        self.assertEqual(code, 0, out)


class UsesTheProjectsOwnVocabulary(unittest.TestCase):
    """`alt-project` renames the effort field to `size` and declares no value field at all.

    Nothing in the filter or the ordering may know the words `effort`, `business_value`, `xs` or
    `critical` — they are one project's vocabulary, and T-002 criterion 7 forbids a built-in list.
    """

    FIXTURE = os.path.join(FIXTURES, "alt-project")

    def test_it_lists_and_orders_on_the_renamed_field(self):
        code, out = run("list", "--root", self.FIXTURE)
        self.assertEqual(code, 0, out)
        self.assertTrue(ids(out), out)

    def test_a_filter_takes_this_projects_status_word(self):
        code, out = run("list", "--state", "todo", "--root", self.FIXTURE)
        self.assertEqual(code, 0, out)
        for line in out.splitlines():
            if line.strip():
                self.assertIn("todo", line)

    def test_the_default_vocabulary_is_not_accepted_here(self):
        code, out = run("list", "--state", "proposed", "--root", self.FIXTURE)
        self.assertEqual(code, 2, out)
        self.assertIn("todo", out, "the error must name what this project does accept")


class FiltersOnAFieldNoVocabularyEnumerates(unittest.TestCase):
    """T-087. The schema promises that a field it does not enumerate is carried, and that naming it
    in a view surfaces it with no code change. That held for both views and broke at the filter —
    the one place a reader goes once the view is long. `work_package` was the field that found it,
    on the day this repository published.

    Every other filter test here uses a vocabulary, which is why the gap survived: the case that
    fails is the one no test had a shape for."""

    def test_a_stored_field_the_schema_does_not_enumerate_can_be_selected_on(self):
        """The value is taken from the data, not named (T-124).

        This used to ask for `--work_package v0.2 --open` and assert rows came back, which pinned a
        fact about the project's *progress* in order to prove one about the *filter* — so the day
        the last open `v0.2` task closed, finishing a milestone turned the suite red. Naming any
        other value only moves the expiry: `v0.2` itself is a label from a grouping the maintainer
        has already re-cut once (T-110).

        **What falsifies it:** `list` ceasing to filter on a field the schema does not enumerate.
        Then either the run is rejected, or it comes back carrying tasks from other work packages,
        and the two assertions below catch one case each.
        """
        every = json.loads(run("list", "--json", "--root", ROOT)[1])
        wanted = [t for t in every if t.get("work_package")][0]
        code, out = run("list", "--work_package", wanted["work_package"], "--root", ROOT)
        self.assertEqual(code, 0, out)
        self.assertIn(wanted["id"], ids(out), out)
        for line in out.splitlines():
            if line.strip():
                self.assertIn(wanted["work_package"], line)

    def test_a_value_nothing_carries_is_an_empty_answer_not_an_error(self):
        """The maintainer's ruling: with no list to check against, the tool cannot tell a typo from
        an empty bucket, so any error it printed would be a guess. Exit 0, no rows."""
        code, out = run("list", "--work_package", "v0.22", "--root", ROOT)
        self.assertEqual(code, 0, out)
        self.assertEqual([], ids(out))

    def test_the_field_name_is_still_checked_and_the_new_ones_are_offered(self):
        """The half that stays validated — the likelier typo — and the place a reader finds the
        spelling of the half that does not."""
        code, out = run("list", "--work_pakcage", "v0.2", "--root", ROOT)
        self.assertEqual(code, 2, out)
        self.assertIn("--work_package", out)

    def test_the_accepted_set_comes_from_the_config_not_from_the_tasks(self):
        """An accepted set read off current contents would make a command's validity depend on when
        it runs. `alt-project` names its own view fields, and they are what it must offer."""
        schema = cli.load_schema(os.path.join(FIXTURES, "alt-project"))
        offered = cli.filter_names(schema)
        for name in list(schema.context_fields) + list(schema.index_columns):
            self.assertIn(name, offered, "a field this project shows but cannot filter on")


class RejectsWhatItCannotAnswer(unittest.TestCase):

    def test_an_unknown_filter_value_names_what_is_accepted(self):
        code, out = run("list", "--status", "nonsense", "--root", ROOT)
        self.assertEqual(code, 2, out)
        self.assertIn("proposed", out)

    def test_an_unknown_filter_name_is_reported(self):
        code, out = run("list", "--wat", "x", "--root", ROOT)
        self.assertEqual(code, 2, out)

    def test_an_unknown_filter_name_is_reported_without_a_value(self):
        """T-113. The shape was checked before the name, so the *likelier* typing — a flag
        remembered wrongly and typed alone — was answered `--wat needs a value`, which invites the
        reader to supply one and reach the useful message by a second mistake."""
        code, out = run("list", "--wat", "--root", ROOT)
        self.assertEqual(code, 2, out)
        self.assertIn("unknown filter", out)
        self.assertIn("accepts:", out)

    def test_an_unknown_flag_is_quoted_as_the_caller_typed_it(self):
        """T-120. `parse_filters` normalises before it complains, so a hyphenated flag came back
        with underscores — the message quoted something the caller could not find in their own
        history, in the one case where they most need to compare it character by character.

        Pinned as the whole string: a substring check for `--wat` passes on both spellings, which
        is how the defect survived a test that already covered this message."""
        code, out = run("list", "--not-a-flag", "--root", ROOT)
        self.assertEqual(code, 2, out)
        self.assertTrue(out.startswith("unknown filter: --not-a-flag."), out)

    def test_a_missing_value_is_quoted_as_the_caller_typed_it(self):
        """The same rule on the other message. It already interpolated the raw argument, so this
        pins behaviour rather than changing it — without it, nothing stops a later edit
        'consistently' normalising both."""
        code, out = run("list", "--blocked-by", "--root", ROOT)
        self.assertEqual(code, 2, out)
        self.assertEqual("--blocked-by needs a value", out.strip())

    def test_a_rejected_value_quotes_the_flag_as_the_caller_typed_it(self):
        """T-122. The third rejection in the same function, and the one T-120's scope did not
        cover. It names the field twice, and the two occurrences keep different spellings on
        purpose: the flag is echoed to be recognised, the field is canonical to be copied.

        Pinned whole, for the reason the T-120 test is — a substring check for `business_value`
        passes on the old message, which is how this survived a suite that already covered it.
        """
        code, out = run("list", "--business-value", "nonsense", "--root", ROOT)
        self.assertEqual(code, 2, out)
        self.assertEqual("--business-value does not take 'nonsense'. This project's "
                         "business_value values are: critical, high, medium, low", out.strip())

    def test_the_underscored_spelling_is_echoed_as_typed_too(self):
        """The other half of *as typed*: echoing must not mean *always hyphenated*, which would
        pass the test above while being the same defect mirrored."""
        code, out = run("list", "--business_value", "nonsense", "--root", ROOT)
        self.assertEqual(code, 2, out)
        self.assertTrue(out.startswith("--business_value does not take 'nonsense'."), out)

    def test_the_hyphen_is_still_accepted_as_a_spelling(self):
        """What the echo change must not touch. Quoting the typed form is about the *message*; the
        two spellings remain one filter, and this is the case that would break if the fix reached
        the normalisation instead."""
        code, out = run("list", "--blocked-by", "T-004", "--root", ROOT)
        self.assertEqual(code, 0, out)

    def test_a_known_filter_with_no_value_still_says_so(self):
        """The branch the reorder must not swallow: `--status` is real, so the missing value is the
        actual complaint. Moving the name check first must not answer this one `unknown filter`."""
        code, out = run("list", "--status", "--root", ROOT)
        self.assertEqual(code, 2, out)
        self.assertIn("needs a value", out)

    def test_limit_with_no_value_still_says_so(self):
        """`--limit` is accepted but is not a filter, so it is absent from the accepted set the
        name check consults. Recognising names first would reject it as unknown unless it is
        recognised too — invisible in the two tests above, since both use real filters."""
        code, out = run("list", "--limit", "--root", ROOT)
        self.assertEqual(code, 2, out)
        self.assertIn("needs a value", out)

    def test_a_flag_is_never_taken_as_a_filters_value(self):
        """T-266. PowerShell drops an empty argument, so `--waiting_on '' --open` arrives without its
        value and the next flag was consumed as one: no rows, exit 0, and a caller told that nothing
        matches. One name per kind, because a vocabulary already refused it and the others did not."""
        for name in ("--status", "--work_package", "--parent"):
            with self.subTest(filter=name):
                code, out = run("list", name, "--open", "--root", ROOT)
                self.assertEqual(code, 2, out)
                self.assertEqual("%s needs a value" % name, out.strip())

    def test_an_empty_value_is_still_a_value(self):
        """The control for the rule above: from a shell that delivers it, empty selects the tasks that
        carry nothing in that field, and refusing a flag must not refuse this too."""
        code, out = run("list", "--waiting_on", "", "--root", ROOT)
        self.assertEqual(code, 0, out)
        self.assertTrue(ids(out), "closed records count, so this does not depend on the open backlog")

    def test_open_and_closed_together_are_refused_in_either_order(self):
        """T-286, finding TM-43. The last one won and nothing said so."""
        for flags in (("--open", "--closed"), ("--closed", "--open")):
            with self.subTest(flags=flags):
                code, out = run("list", *(flags + ("--root", ROOT)))
                self.assertEqual(2, code, out)
                self.assertIn("--open", out)
                self.assertIn("--closed", out)
                self.assertNotIn("\t", out)

    def test_the_same_one_twice_is_no_contradiction(self):
        self.assertEqual(run("list", "--open", "--root", ROOT), run("list", "--open", "--open", "--root", ROOT))

    def test_nothing_is_printed_before_the_error(self):
        code, out = run("list", "--status", "nonsense", "--root", ROOT)
        self.assertNotIn("\t", out, "the error must arrive before any listing output")


class SelectsWhatCarriesNothing(unittest.TestCase):
    """T-267. An empty value cannot be typed in PowerShell, and a link or a vocabulary never took one."""

    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.root)
        config = cli.read(os.path.join(PKG, "taskmd", "defaults", "config.md"))
        cli.write(os.path.join(self.root, ".taskmd", "config.md"), config.replace(
            "index_columns: [work_package, status, phase]", "index_columns: [status, due, waiting_on]"))
        self.task("T-001", "due: 2027-03-02\nwaiting_on: the bank\neffort: s\n")
        self.task("T-002", "due: 2027-01-05\nwaiting_on: none\nparent: T-001\n")
        self.task("T-003", "waiting_on: []\neffort: m\n")
        self.task("T-004", "due: 2027-02-01\nblocked_by: [T-003]\neffort: null\n")
        self.task("T-005", "effort: l\n")

    def task(self, tid, extra, status="proposed"):
        cli.write(os.path.join(self.root, "tasks", "%s-x.md" % tid),
                  "---\nid: %s\ntitle: Task %s\ntype: admin\nstatus: %s\nphase: specify\n%s---\n\n# %s\n"
                  % (tid, tid, status, extra, tid))

    def ids(self, *args):
        code, out = run("list", *(args + ("--root", self.root)))
        self.assertEqual(0, code, out)
        return [line.split("\t")[0] for line in out.splitlines()]

    def test_a_plain_field_that_is_absent_null_or_an_empty_list(self):
        self.assertEqual({"T-002", "T-003", "T-004", "T-005"}, set(self.ids("--without", "waiting_on")))

    def test_an_enumerated_field_which_a_filter_refuses_to_match_as_empty(self):
        self.assertEqual({"T-002", "T-004"}, set(self.ids("--without", "effort")))
        self.assertEqual(2, run("list", "--effort", "", "--root", self.root)[0])

    def test_a_link_from_either_end(self):
        self.assertNotIn("T-002", self.ids("--without", "parent"))
        self.assertNotIn("T-001", self.ids("--without", "children"))
        self.assertEqual([], self.ids("--parent", ""))

    def test_it_repeats_and_combines_with_a_filter(self):
        self.assertEqual(["T-002"], self.ids("--without", "waiting-on", "--without", "effort",
                                             "--parent", "T-001", "--open"))

    def test_a_missing_field_and_an_unknown_one_are_told_apart(self):
        for flag in ("--without", "--sort"):
            self.assertIn("needs a value", run("list", flag, "--root", self.root)[1])
            self.assertIn("needs a value", run("list", flag, "--open", "--root", self.root)[1])
            code, out = run("list", flag, "colour", "--root", self.root)
            self.assertEqual(2, code)
            self.assertIn("unknown filter: --colour. This project accepts: --blocked_by", out)

    def test_a_field_named_like_an_option_is_said_to_be_out_of_reach(self):
        config = os.path.join(self.root, ".taskmd", "config.md")
        self.assertNotIn("note: ", run("list", "--help", "--root", self.root)[1])
        cli.write(config, cli.read(config).replace("[status, due, waiting_on]", "[status, due, without]"))
        self.assertIn("note: --without is an option here", run("list", "--help", "--root", self.root)[1])


class ATaskMaySayWhomItWaitsFor(unittest.TestCase):
    """T-282, findings TM-06 and TM-07: the statuses `METHOD.md` names, and the field for a person."""

    METHOD = os.path.join(PKG, "docs", "METHOD.md")

    def project(self, tasks, config=None):
        root = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, root)
        os.mkdir(os.path.join(root, "tasks"))
        for number, (status, phase, extra) in enumerate(tasks, 1):
            tid = "T-%03d" % number
            cli.write(os.path.join(root, "tasks", tid + "-x.md"),
                      "---\nid: %s\ntitle: Task %s\ntype: admin\nstatus: %s\nphase: %s\n%s---\n\n# %s\n"
                      % (tid, tid, status, phase, extra, tid))
        if config:
            cli.write(os.path.join(root, ".taskmd", "config.md"), config)
        self.assertIn(run("index", "--root", root)[0], (0, 1))
        return root

    def test_the_table_names_every_status_of_the_default_settings_and_no_other(self):
        """The words live in the settings and the method says when to write each, so both name them."""
        table = [line for line in cli.read(self.METHOD).split("| What is true | Status |", 1)[1].split("\n\n", 1)[0]
                 .splitlines() if line.startswith("| ")]
        named = set(re.findall(r"`([a-z_]+)`", " ".join(line.split("|")[2] for line in table)))
        self.assertEqual(set(cli.load_schema(self.project([])).statuses), named)

    def test_check_accepts_each_of_them(self):
        root = self.project([("proposed", "specify", ""), ("in_progress", "plan", ""), ("specified", "specify", ""),
                             ("planned", "plan", ""), ("review", "implement", ""), ("done", "review", ""),
                             ("cancelled", "plan", ""), ("blocked", "plan", "blocked_by: [T-001]\n"),
                             ("in_progress", "implement", "waiting_on: Ann, for the price of #12\n")])
        code, out = run("check", "--root", root)
        self.assertEqual(0, code, out)

    def test_the_default_settings_can_leave_out_what_waits_and_no_line_gains_a_column(self):
        root = self.project([("planned", "plan", "waiting_on: the bank\n"), ("planned", "plan", "")])
        self.assertEqual("T-001\tplanned\t-\tplan\tTask T-001\nT-002\tplanned\t-\tplan\tTask T-002\n",
                         run("list", "--root", root)[1])
        self.assertEqual("T-002", run("list", "--open", "--without", "waiting_on", "--root", root)[1][:5])
        self.assertIn("waiting_on the bank", run("context", "T-001", "--root", root)[1])

    def test_settings_of_ones_own_that_lack_it_are_told_what_to_add_and_that_works(self):
        default = cli.read(os.path.join(PKG, "taskmd", "defaults", "config.md"))
        copied = re.sub(r"(?m)^context_fields: .*$", "context_fields: [status, phase]", default)
        root = self.project([("planned", "plan", "waiting_on: the bank\n"), ("planned", "plan", "")], copied)
        code, out = run("list", "--without", "waiting_on", "--root", root)
        self.assertEqual(2, code, out)
        self.assertIn("name it in context_fields", out)
        cli.write(os.path.join(root, ".taskmd", "config.md"),
                  copied.replace("context_fields: [status, phase]", "context_fields: [status, phase, waiting_on]"))
        self.assertEqual("T-002", run("list", "--without", "waiting_on", "--root", root)[1][:5])


class OrdersByAFieldTheProjectChose(SelectsWhatCarriesNothing):
    """T-274. What is due next, without a session sorting rows by hand."""

    def test_the_earliest_comes_first_and_a_blocker_takes_the_date_of_what_it_holds_up(self):
        self.assertEqual(["T-002", "T-003", "T-004", "T-001", "T-005"], self.ids("--sort", "due"))
        rows = run("list", "--sort", "due", "--root", self.root)[1].splitlines()
        self.assertIn("2027-02-01*", rows[1])
        self.assertNotIn("*", "".join(rows[:1] + rows[2:]))

    def test_a_blocker_with_a_date_of_its_own_keeps_it(self):
        """Only a missing value is borrowed, or a line would stand out of order with nothing to say why."""
        self.task("T-003", "due: 2027-04-01\n")
        out = run("list", "--sort", "due", "--root", self.root)[1]
        self.assertEqual(["T-002", "T-004", "T-001", "T-003", "T-005"], [l.split("\t")[0] for l in out.splitlines()])
        self.assertNotIn("*", out)

    def test_a_finished_task_lends_its_blocker_nothing(self):
        self.task("T-004", "due: 2020-02-01\nblocked_by: [T-003]\n", status="done")
        self.assertEqual(["T-002", "T-001"], self.ids("--open", "--sort", "due")[:2])

    def test_who_has_to_act_is_the_other_flag(self):
        self.assertEqual(["T-002", "T-003", "T-004", "T-005"],
                         self.ids("--sort", "due", "--without", "waiting_on"))

    def test_an_enumerated_field_sorts_in_its_declared_order_and_is_shown(self):
        out = run("list", "--sort", "effort", "--root", self.root)[1]
        self.assertEqual(["T-001", "T-003", "T-005"], [l.split("\t")[0] for l in out.splitlines()][:3])
        self.assertIn("\ts\t", out.splitlines()[0])

    def test_a_link_has_no_order(self):
        code, out = run("list", "--sort", "parent", "--root", self.root)
        self.assertEqual(2, code)
        self.assertIn("is a link", out)

    def test_the_default_order_and_its_columns_do_not_move(self):
        plain = run("list", "--root", self.root)[1]
        self.assertEqual(["T-003", "T-005", "T-002", "T-001", "T-004"], [l.split("\t")[0] for l in plain.splitlines()])
        self.assertNotIn("*", plain)


class RendersBothForms(unittest.TestCase):

    def test_the_line_form_is_tab_separated(self):
        code, out = run("list", "--limit", "1", "--root", ROOT)
        self.assertEqual(code, 0, out)
        self.assertGreaterEqual(len(out.splitlines()[0].split("\t")), 4, out)

    def test_json_parses_and_carries_the_same_ids(self):
        code, out = run("list", "--json", "--root", ROOT)
        self.assertEqual(code, 0, out)
        data = json.loads(out)
        line = run("list", "--root", ROOT)[1]
        self.assertEqual([t["id"] for t in data], ids(line))


def accepted(root):
    """The filter names a project takes, read from the command's own rejection line.

    Derived, never typed: it is the same string `list --help` prints, so this cannot drift from what
    the tool accepts without the tool's own message changing first.
    """
    out = run("list", "--a-flag-no-project-has", "x", "--root", root)[1]
    assert "This project accepts:" in out, out
    names = out.split("This project accepts:")[1].strip().splitlines()[0]
    return sorted(n.strip().lstrip("-") for n in names.split(",") if n.strip())


class TheMachineFormCarriesWhatItCanFilterOn(unittest.TestCase):
    """A caller that can select on a field can read it back from `--json` (T-217).

    Before this, `--effort xs` selected correctly and the object carried no `effort`, so a machine
    caller had to trust the filter blindly: it could not confirm what it asked for, group by the
    value, or sort on it without opening every task file - the thing this tool exists to stop.

    **The two sides are derived from the same place**, `filter_names()`: the flags come from the
    command's own rejection line and the keys from its own JSON, so neither list is typed here and
    the two cannot drift apart again.
    """

    ALT = os.path.join(FIXTURES, "alt-project")

    def check(self, root):
        names = accepted(root)
        self.assertTrue(names, "no filter names were read from %s, so this test is vacuous" % root)
        rows = json.loads(run("list", "--limit", "1", "--json", "--root", root)[1])
        self.assertTrue(rows, "no task came back from %s, so there is no object to inspect" % root)
        missing = [name for name in names if name not in rows[0]]
        self.assertEqual([], missing,
                         "list accepts --%s as a filter and the machine form carries no such key, "
                         "so a caller cannot read back what it selected on. Keys: %s"
                         % (", --".join(missing), sorted(rows[0])))

    def test_on_this_project(self):
        self.check(ROOT)

    def test_on_a_project_with_a_different_schema(self):
        """`alt-project` names different fields, so a pass here is about the rule and not about
        this repository's own config happening to line up."""
        self.check(self.ALT)


class WritesNothing(unittest.TestCase):
    """`docs/SCOPE.md` §1 Invisibility, and T-022's no-cache constraint: listing is a read."""

    def snapshot(self, folder):
        out = {}
        for base, dirs, files in os.walk(folder):
            for name in files:
                path = os.path.join(base, name)
                with open(path, "rb") as fh:
                    out[os.path.relpath(path, folder)] = fh.read()
        return out

    def test_the_tree_is_byte_identical_afterwards(self):
        folder = os.path.join(FIXTURES, "ordering")
        before = self.snapshot(folder)
        run("list", "--root", folder)
        run("list", "--json", "--root", folder)
        run("list", "--limit", "1", "--root", folder)
        self.assertEqual(self.snapshot(folder), before)


if __name__ == "__main__":
    unittest.main(verbosity=2)
