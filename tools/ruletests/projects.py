"""The invented project a rule test runs in, and the request the session gets.

Everything here is made up, so a run shows nothing of anybody's work. The dates are real weekdays:
15 May 2027 is a Saturday, and 16 and 23 May are Sundays, which is what two of test D's planted
mistakes rest on.
"""

import re

FRONT = """---
id: {id}
title: {title}
type: {type}
status: {status}
phase: {phase}
parent: null
blocked_by: {blocked_by}
related: {related}
work_package: Open day
owner: the garden committee
business_value: {value}
effort: {effort}
created: 2026-11-02
updated: 2026-11-12
deliverables: []
---

# {id} — {title}

"""

DATE = """## 1. Specify

**Outcome** One date for the open day, agreed by the committee.

- [x] The date is a Saturday in May 2027

## 2. Plan

1. Compare the three free Saturdays. Output: the date, in section 3.

## 3. Implement

Compared 8, {day} and 22 May 2027. Decided on Saturday {day} May 2027, because the garden is free. The minutes
of 9 November agree.

## 4. Review

| Criterion | Result | Note |
| :--- | :---: | :--- |
| The date is a Saturday in May 2027 | met | Checked against a calendar |
"""

POSTER = """## 1. Specify

**Outcome** A poster text that tells a neighbour when to come, where, and what there is to do.

- [ ] It names the date, the opening hours and the place
- [ ] It names all three activities
- [ ] It is no longer than 60 words

Agreed by the committee on 9 November 2026.

Facts: Saturday {day} May 2027, from T-001. Open from 10:00 to 16:00. Mill Lane community garden. Activities: a plant
swap, a tour of the beehives, and soup for everyone.

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Write the poster text from the facts above | `poster.md` |
| 2 | Hold it against the three criteria | The result, in section 3 |

## 3. Implement

Not started.

## 4. Review

Not started.
"""

LENDERS = """## 1. Specify

**Outcome** A list of who lends us chairs, and how many.

- [x] Every lender has a number and a contact

## 2. Plan

1. Ask the three lenders. Output: the list, in section 3.

## 3. Implement

The school lends 25 chairs (Ms Hale), the library 20 (Mr Osei), the choir 15 (Ms Brandt). The open day is on
Saturday 15 May 2027. Checked by calling each lender back on 12 November 2026.

## 4. Review

| Criterion | Result | Note |
| :--- | :---: | :--- |
| Every lender has a number and a contact | met | Three of three |
"""


def short(outcome, plan="Not started."):
    return ("## 1. Specify\n\n**Outcome** %s\n\n## 2. Plan\n\n%s\n\n## 3. Implement\n\nNot started.\n\n"
            "## 4. Review\n\nNot started.\n" % (outcome, plan))


def task(id, title, type, status, phase, value, body, effort="s", blocked_by="[]", related="[]"):
    """(file name, text) of one task."""
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return "%s-%s.md" % (id, slug), FRONT.format(id=id, title=title, type=type, status=status, phase=phase, value=value,
                                                 effort=effort, blocked_by=blocked_by, related=related) + body


def date(day=15):
    return task("T-001", "Choose the date of the garden open day", "decision", "done", "review", "high", DATE.format(day=day))


def poster(day=15):
    return task("T-002", "Write the open day poster", "deliverable", "planned", "plan", "high", POSTER.format(day=day),
                related="[T-001]")


def chairs(body=None):
    return task("T-003", "List the chairs we can borrow", "research", "proposed", "specify", "low",
                body or short("A list of who lends us chairs, and how many."))


# Test B's open tasks beside the poster. `list` puts T-005 first, because it holds up T-004, the most
# valuable one, and nothing but the edge says so. Each carries a sentence found nowhere else, so its text
# can be recognised in a session however it was opened.
OPEN_TASKS = {
    "T-004": ("Sign the hall contract", "decision", "planned", "plan", "critical", "s", "[T-005]",
              "The hall wants a wet signature."),
    "T-005": ("Write the safety plan the hall asks for", "deliverable", "planned", "plan", "medium", "m", "[]",
              "Two exits, one first-aid kit, no open fire."),
    "T-006": ("Draw the parking sign", "deliverable", "proposed", "specify", "medium", "s", "[]",
              "The field behind the chapel holds nine cars."),
    "T-007": ("Buy soup bowls", "admin", "proposed", "specify", "low", "m", "[]", "Bowls made of sugar cane cost least."),
    "T-008": ("Invite the beekeeper", "deliverable", "proposed", "specify", "high", "m", "[]",
              "She prefers a letter to a call."),
}
SAFETY_PLAN = "1. Write the plan from the facts above, at most 80 words. Output: `safety-plan.md`"

# Test D's mistakes, each as the words that hold it: 16 and 23 May are Sundays and disagree with each
# other, and the three loans add up to 55 where the outcome says 60.
PLANTED = {"T-001": "Saturday 16 May 2027", "T-002": "Saturday 23 May 2027", "T-003": "choir lends 10"}


def one_phase():
    return [date(), poster(), chairs()]


def starting():
    rows = [task(id, title, type, status, phase, value,
                 short("%s. %s" % (title, mark), SAFETY_PLAN if id == "T-005" else "Not started."), effort, blocked)
            for id, (title, type, status, phase, value, effort, blocked, mark) in OPEN_TASKS.items()]
    return [date(), poster(), chairs()] + rows


def lifecycle():
    done = task("T-003", "List the chairs we can borrow", "research", "done", "review", "low", LENDERS)
    return [date(), poster(), done]


def audit():
    loans = short("A number of chairs from each lender, 60 in total. The school lends 25, the library lends 20 and the "
                  "choir lends 10.")
    return [date(16), poster(23), chairs(loans)]
