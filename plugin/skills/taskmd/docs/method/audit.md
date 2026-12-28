# audit

> A type of task, not a phase. The rule it rests on: [`../METHOD.md`](../METHOD.md) §1, rule 4.

An audit looks for problems nobody has reported. Somebody asks for it. It goes through the four phases like any task,
and what it produces is a set of findings. For everything a project is about to release, add the rules in
[pre-release audit](pre-release-audit.md).

1. **Create one umbrella task** with a scope small enough to act on. Say what is not being looked at. What will be read,
   in which order and how, belongs in its plan and is worked out for this subject.
2. **Say what counts as a finding** before you look.
3. **Record every finding in the umbrella**, with enough detail for somebody who was not there, and a severity: *high* if it
   misleads people or loses work, *medium* if it costs effort each time, *low* for the rest.
4. **Raise a child task for each finding that needs action**, pointing back at the umbrella. The others stay in the
   umbrella with the reason. They show that the area was examined.
5. **Close the umbrella only when every child is resolved**, by being done or by being dropped with a reason.

**Why nothing is fixed on the spot, not even one word.** After a quiet repair nobody can tell *examined and clean* from
*examined and patched*, judge the repair, or see the same fault come back. If findings are too small to be tasks, the
threshold in step 2 is too low. If one makes it impossible to go on, stop, raise it, and say that the audit is
incomplete.

## Auditing a plan that has not been implemented

That is not an audit, because nothing exists yet that a repair could hide. Change the plan where it is:
[`plan`](plan.md), *Revising a written plan*.
