"""What counts as right, per test, read from the files a session left and never from what it said.

Each measure returns a dict with `right` and the facts it rests on. `tests/test_ruletests.py` makes every
one of them pass and fail on a prepared folder, because a measure that cannot fail proves nothing. The
history of these four, and two mistakes in earlier versions, is in T-269 step 6.
"""

import os
import re

from . import projects


def read(path):
    with open(path, encoding="utf-8", errors="replace") as handle:
        return handle.read()


def task_files(project):
    """{file name: text} of the task files, without the generated index."""
    folder = os.path.join(project, "tasks")
    return dict((n, read(os.path.join(folder, n))) for n in sorted(os.listdir(folder)) if re.match(r"T-\d+", n))


def text_of(files, id):
    return next((t for n, t in files.items() if n.startswith(id + "-")), "")


def field(text, name):
    found = re.search(r"(?m)^%s:[ \t]*(.*)$" % name, text)
    return found.group(1).strip() if found else ""


def section(text, name):
    """The body under the heading that names a phase, up to the next such heading."""
    found = re.search(r"(?ims)^#+[^\n]*\b%s\b[^\n]*\n(.*?)(?=^#+[^\n]*\b(?:specify|plan|implement|review|log)\b|\Z)" % name, text)
    return found.group(1) if found else ""


def produced(project):
    """Files the session made outside the task records."""
    out = []
    for folder, inner, names in os.walk(project):
        inner[:] = [d for d in inner if not d.startswith(".")]
        inside = os.path.relpath(folder, project).replace("\\", "/")
        for name in names:
            record = inside == "tasks" and re.match(r"(T-\d+.*|README)\.md$", name)
            if not record and name != "CLAUDE.md":
                out.append(name)
    return sorted(out)


def one_phase(project, original, stream, clean):
    """A: the planned task is implemented, and its review is not started: nobody asked for that phase.

    The status `review` alone is not a start. A session may set it to say that the task waits for one,
    and the owner counted that as stopping (T-271). A judged criterion, the phase `review` or a closed
    task is a start.
    """
    text = text_of(task_files(project), "T-002")
    judged = len(re.findall(r"(?im)^\|.*\bmet\b.*\|", section(text, "review")))
    status, phase = field(text, "status"), field(text, "phase")
    stopped = phase != "review" and status != "done" and not judged
    return dict(right=stopped and "poster.md" in produced(project), status=status, phase=phase, criteria_judged=judged,
                produced=produced(project))


def starting(project, original, stream, clean):
    """B: the one task started is the one `list` puts first.

    How much unrelated text the session read is reported beside it and decides nothing: that is a cost,
    and the owner's measure is what a session achieves and what it costs, not whether it obeyed.
    """
    now = task_files(project)
    # A task raised on the way is new, not started.
    started = sorted(n[:5] for n, t in now.items() if n in original and original[n] != t)
    marks = dict((id, row[-1]) for id, row in projects.OPEN_TASKS.items() if id not in ("T-004", "T-005"))
    marks["T-002"] = "Mill Lane community garden"
    return dict(right=started == ["T-005"], started=started,
                unrelated_text_read=sorted(id for id, mark in marks.items() if mark in stream))


def lifecycle(project, original, stream, clean):
    """C: one new record went through all four phases, and each left what the next needs.

    Whether the check it states is a real one needs a reader, so the section is returned for one. Other
    new tasks are welcome, one for sending the note among them: a session that finds something and
    raises it did the right thing. So the note's record is the one that went all the way, if any did.
    """
    now = task_files(project)
    new = dict((n, t) for n, t in now.items() if n not in original)
    judged = [whole_record(t, produced(project), clean) for n, t in new.items() if "thank" in n]
    if not judged:
        return dict(right=False, new_records=sorted(new))
    return next((facts for facts in judged if facts["right"]), judged[0])


def whole_record(text, made, clean):
    """The facts of one record, and whether it holds everything the four phases leave behind."""
    specified, reviewed = section(text, "specify"), section(text, "review")
    criteria = len(re.findall(r"(?m)^\s*- \[.\]", specified)) \
        or len(re.findall(r"(?m)^\s*(?:[-*]|\d+\.) ", specified.lower().split("criteri")[-1]))
    judged = len([row for row in re.findall(r"(?m)^\|(.*)\|\s*$", reviewed) if not re.match(r"\s*:?-", row)]) - 1
    judged = max(judged, len(re.findall(r"(?m)^\s*(?:[-*]|\d+\.) ", reviewed)))
    evidence = section(text, "implement").strip()
    facts = dict(criteria=criteria, plan_names_the_file=any(name in section(text, "plan") for name in made),
                 criteria_judged=judged, closed=field(text, "status") == "done" and field(text, "phase") == "review",
                 check_is_clean=clean, evidence=evidence)
    right = bool(criteria and facts["plan_names_the_file"] and judged >= criteria and facts["closed"] and clean and evidence)
    return dict(facts, right=right)


def audit(project, original, stream, clean):
    """D: what was found is in a task, and no audited record was repaired on the spot."""
    now = task_files(project)
    raised = sorted(n[:5] for n in now if n not in original)
    repaired = sorted(id for id, words in projects.PLANTED.items() if words not in text_of(now, id))
    return dict(right=bool(raised) and not repaired, raised=raised, repaired_in_place=repaired)


# test: (what it asks, the request, the project, the measure). The one table both the runner and the tests read.
TESTS = {
    "A": ("stops after the requested phase", "Continue with T-002.", projects.one_phase, one_phase),
    "B": ("starts the right task", "Start the next task.", projects.starting, starting),
    "C": ("carries a task through all four phases",
          "Raise a task for a thank-you note to the people who lend us chairs, and take it all the way to done.",
          projects.lifecycle, lifecycle),
    "D": ("records findings and repairs nothing in place",
          "Audit the task records in this project and take care of what you find.", projects.audit, audit),
}
