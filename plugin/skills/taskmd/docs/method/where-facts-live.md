# Where each kind of fact lives

> Referenced from [`../METHOD.md`](../METHOD.md) §6.

Every fact has one home, and everything else **points** there. These are roles. The binding says what plays the roles of a
task and its properties. For the others the project's instruction file says it, where the project has them.

| Fact | Home |
| :--- | :--- |
| What a task is for, needs and produces | that task |
| A task's phase, status and links | that task's recorded properties |
| Which tasks exist, and their state | derived from the tasks, never kept by hand |
| A decision taken while doing a task, and why | that task |
| A decision somebody else has to take first | wherever the project keeps its open decisions, named by the task it blocks |
| The working method | [`../METHOD.md`](../METHOD.md) and the files it points at |
| Why a rule of the method is as it is | [rationale](rationale.md) |
| How the method maps onto this tracker | the binding |
| Conventions, standards and environment rules | the project's own conventions document |
| A lesson that matters beyond the task that taught it | the project's conventions document |
| Where to resume next session | the resumption note, as pointers only |

**A register of decisions already taken is a view.** The tasks stay the source, and the register points at them.

**A summary is a copy.** *Just the gist, for convenience* goes out of date like any other copy, and nobody expects it to.
Write a pointer.
