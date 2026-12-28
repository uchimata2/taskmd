---
# This project's settings and nothing else. What each one means, and what may be written here, is in the
# file taskmd ships: plugin/skills/taskmd/taskmd/defaults/config.md
id_field: id
id_prefix: T-
id_width: 3
title_field: title
tasks_dir: tasks
status_field: status
open_statuses: [proposed, specified, planned, in_progress, blocked, review]
blocked_status: blocked
deliverables_field: deliverables
value_field: business_value
effort_field: effort
after_write: none
context_fields: [status, phase, type, work_package, owner, adopter_visible, waiting_on]
index_columns: [work_package, status, phase]
---

## Edges

| Field | Kind | Derives |
| :--- | :--- | :--- |
| parent | hierarchy | children |
| blocked_by | dependency | blocks |
| related | soft | - |

## Vocabularies

| Field | Values |
| :--- | :--- |
| status | proposed, specified, planned, in_progress, blocked, review, done, cancelled |
| phase | specify, plan, implement, review |
| type | analysis, decision, deliverable, research, fix, admin, audit |
| business_value | critical, high, medium, low |
| effort | xs, s, m, l, xl |
