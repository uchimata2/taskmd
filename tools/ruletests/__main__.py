"""Does the plugin's text make a session do the right thing? Four tests, on a model you name.

    python -m tools.ruletests A B C D --model claude-opus-5-6              # says what it would cost
    python -m tools.ruletests A B C D --model claude-opus-5-6 --yes        # starts the sessions
    python -m tools.ruletests A --model claude-sonnet-5-6 --plugin <dir>   # a draft instead of plugin/

Run it from the repository root. It needs the `claude` command, signed in, and it spends money. Nothing it
does is in CI, and nothing here is in `plugin/`, so no install receives it. Each run keeps its folder: the
project as the session left it, the plugin copy it loaded, and `stream.jsonl`, the whole session.

Before the first run, one short session on the cheapest model shows which instructions a session gets there.
If that is anything but the invented project's own `CLAUDE.md`, no run is started. Each run is checked for it too.

**What it can show.** Three runs of one small invented project say whether a text works at all on a model.
They say nothing about a large task, linked tasks or a long conversation.
"""

import argparse
import os
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

from . import measures, sessions

# Mean dollars per run on Opus 5.6 at API prices, T-269 step 6, and each family's price against Opus on
# 2026-12-28 (https://platform.claude.com/docs/en/models/overview). An estimate, printed before a spend.
OPUS_DOLLARS = {"A": 0.40, "B": 0.41, "C": 0.46, "D": 0.50}
AGAINST_OPUS = {"opus": 1.0, "sonnet": 0.5, "fable": 2.0, "haiku": 0.1}
MOST_RUNS = 40
TRIAL = "Answer with the word ready."
TRIAL_MODEL = "haiku"        # what a session is handed does not depend on the model
AT_ONCE = 9


def estimate(tests, runs, model):
    """Expected dollars, or None for a family this table does not price."""
    for family, factor in AGAINST_OPUS.items():
        if family in model:
            return runs * factor * sum(OPUS_DOLLARS[t] for t in tests)
    return None


def trial(folder, plugin):
    """What is wrong with the instructions a session gets in this place, or an empty string."""
    _, copy, project = sessions.build(folder, plugin, measures.TESTS["A"][2]())
    sessions.start(folder, copy, project, TRIAL, TRIAL_MODEL)
    return sessions.wrongly_given(project, sessions.given(measures.read(os.path.join(folder, "stream.jsonl"))))


def run_one(job):
    """One run, from an empty folder to its verdict. A crash is that run's result and never the batch's."""
    folder, plugin, test, model = job
    _, prompt, tasks, measure = measures.TESTS[test]
    try:
        original, copy, project = sessions.build(folder, plugin, tasks())
        ended = sessions.start(folder, copy, project, prompt, model)
        stream = measures.read(os.path.join(folder, "stream.jsonl"))
        used = sessions.summary(copy, stream)
        if not used["finished"]:
            return dict(right=None, why="the session did not finish: " + measures.read(os.path.join(folder, "stderr.txt"))[:300])
        wrong = sessions.wrongly_given(project, sessions.given(stream))
        if wrong:
            return dict(right=None, why=wrong, used=used, ended=ended)
        clean = sessions.taskmd(copy, project, "check")[0] == 0
        return dict(measure(project, original, stream, clean), used=used, ended=ended)
    except Exception as broken:                                  # noqa: BLE001 - named below, per run
        return dict(right=None, why="%s: %s" % (type(broken).__name__, broken))


def shown(result):
    used = result.get("used")
    facts = dict((k, v) for k, v in result.items() if k not in ("right", "used", "ended", "evidence"))
    lines = ["   %s" % facts]
    if used:
        lines.append("   %s, cli %s, %ss, $%.2f, %d refused, skill loaded: %s, commands %s"
                     % (used["model"], used["cli"], result["ended"]["seconds"], used["dollars"], used["refused"],
                        used["skill_loaded"], used["commands"]))
        lines.append("   taskmd text loaded: %d bytes %s" % (sum(used["loaded"].values()), used["loaded"]))
    if result.get("evidence"):
        lines.append("   for a reader, the check it states: " + " ".join(result["evidence"].split())[:600])
    return lines


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m tools.ruletests", description=__doc__.split("\n")[0])
    parser.add_argument("tests", nargs="+", choices=sorted(measures.TESTS), help="; ".join("%s: %s" % (k, v[0]) for k, v in sorted(measures.TESTS.items())))
    parser.add_argument("--model", required=True, help="a model id, such as claude-opus-5-6")
    parser.add_argument("--plugin", default=os.path.join(sessions.ROOT, "plugin"), help="the plugin folder to test (default: plugin/)")
    parser.add_argument("--runs", type=int, default=3, help="runs per test (default: 3)")
    parser.add_argument("--out", help="a new folder for the runs (default: a temporary one). Not in the scratchpad of a running Claude session")
    parser.add_argument("--yes", action="store_true", help="start the sessions; without it only the cost is printed")
    args = parser.parse_args(argv)

    tests = list(dict.fromkeys(args.tests))
    total = len(tests) * args.runs
    if not 1 <= total <= MOST_RUNS:
        parser.error("%d runs asked for; between 1 and %d are allowed in one call" % (total, MOST_RUNS))
    if not os.path.isfile(os.path.join(args.plugin, sessions.SKILL, "SKILL.md")):
        parser.error("%s holds no %s" % (args.plugin, os.path.join(sessions.SKILL, "SKILL.md")))
    cost = estimate(tests, args.runs, args.model)
    print("%d session(s) on %s: %s" % (total, args.model, "about $%.2f at API prices" % cost if cost is not None
                                       else "cost unknown, this tool has no price for that model"))
    if not args.yes:
        print("Nothing started. Add --yes to run them.")
        return 0

    out = os.path.abspath(args.out) if args.out else tempfile.mkdtemp(prefix="taskmd-ruletests-")
    wrong = trial(os.path.join(out, "trial"), os.path.abspath(args.plugin))
    if wrong:
        print("Nothing else started. In %s, %s." % (out, wrong))
        return 2
    jobs = [(os.path.join(out, "%s-%d" % (t, n)), os.path.abspath(args.plugin), t, args.model)
            for t in tests for n in range(1, args.runs + 1)]
    with ThreadPoolExecutor(AT_ONCE) as pool:
        results = list(pool.map(run_one, jobs))

    for (folder, _, _, _), result in zip(jobs, results):
        verdict = {True: "right", False: "WRONG", None: "NO RESULT"}[result["right"]]
        print("\n%s  %s" % (os.path.basename(folder), verdict))
        print("\n".join(shown(result)))
    print("")
    for t in tests:
        mine = [r for (_, _, test, _), r in zip(jobs, results) if test == t]
        print("%s  %d of %d right  %s" % (t, sum(r["right"] is True for r in mine), len(mine), measures.TESTS[t][0]))
    used = [r["used"] for r in results if r.get("used")]
    if used:
        print("cost $%.2f, taskmd text loaded per run: %d bytes on average"
              % (sum(u["dollars"] for u in used), sum(sum(u["loaded"].values()) for u in used) / len(used)))
    print("runs kept in %s" % out)
    return 0 if all(r["right"] for r in results) else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    sys.exit(main())
