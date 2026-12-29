# Contributing

I maintain taskmd alone, so a small and finished change has the best chance.

## Something is wrong, or missing

[Open an issue](https://github.com/uchimata2/taskmd/issues/new/choose). The best report has the command you ran, what it printed and what you
expected. `taskmd --version` says which copy ran, and that's often the answer already.

If a text confused you, that's a fault too, and I'd like to hear about it. Quote the sentence.

## You want to change something

For anything bigger than a repair, open an issue first and say what you want to do. [What taskmd is not meant to do](docs/SCOPE.md) is
written down, and it would be a pity if you built one of those things.

1. Fork the repository and start from the branch `next`. `master` holds the last release, and people install from it.
2. Write a test that fails without your change.
3. Run all the tests. It takes about half a minute:

   ```bash
   python tools/run_tests.py
   ```

   On Windows, put Git's `bin` folder on the path first. Otherwise some tests are skipped, and the last line says how many.
4. Open the pull request against `next`.

You don't need to install anything: taskmd and its tests use what comes with Python, and it should stay that way. It also has to run on Windows
and on Linux.

## How this project works

taskmd is kept with taskmd. Every change has a task in [`tasks/`](tasks/README.md), with the reason and what was tried. You don't have to
write one. I do that when I take your change over.

Much of the code and most of these texts are written with Claude. I decide what goes in.
