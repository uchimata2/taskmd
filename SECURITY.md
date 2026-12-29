# Security

taskmd runs on your machine, reads the Markdown files of your project and writes one file, the table of your tasks (`tasks/README.md`). It doesn't go online and
collects nothing. The only programs it starts are `git` and, if your settings name one, a command of your own (`after_write`).

If you find a way to make it do something else, please don't open a public issue. Use *Report a vulnerability* on the
[Security page](https://github.com/uchimata2/taskmd/security) of this repository. Only I can read that.

Repairs go into the latest release, and older ones don't get them.
