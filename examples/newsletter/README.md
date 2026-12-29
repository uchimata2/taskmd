# A small project kept with taskmd

An invented one: a community garden wants to send its spring newsletter. There are four tasks.

| Look at | To see |
| :--- | :--- |
| [`tasks/README.md`](tasks/README.md) | The index. taskmd wrote it, and nobody edits it |
| [`T-001`](tasks/T-001-send-the-spring-newsletter.md) | A task that waits for two others. That is written here and nowhere else |
| [`T-002`](tasks/T-002-get-the-photos-from-ann.md) | A task that waits for a person |
| [`T-003`](tasks/T-003-write-the-text.md) | A finished task. It is small, so each of its four phases took a line or two |

To try the commands on it, clone the repository, go into this folder and run them from there. Nothing has to be installed:

```bash
../../plugin/bin/taskmd list --open
../../plugin/bin/taskmd context T-002
```

On Windows it is `..\..\plugin\bin\taskmd.cmd`.

<!-- taskmd:reader-table -->
