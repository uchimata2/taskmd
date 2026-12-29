"""Build a run's folder, start one headless Claude Code session in it, and read what it did.

A run gets its own copy of the plugin and its own project, and loads project settings only. So a run
cannot see another one, and neither the installed plugins nor the user's settings are read or written.

Claude Code also takes the instruction files of every folder above a project. The home folder is one of them
when the runs lie in the usual temporary folder, and its `.claude/CLAUDE.md` is the personal file of whoever
runs this. `start` excludes them all. `given` reads back what a session really got, because where the runs lie
decides that too: in the scratchpad of a running Claude session, not even the project's own file is handed over.
"""

import glob
import json
import os
import re
import shutil
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SKILL = os.path.join("skills", "taskmd")
TIMEOUT_SECONDS = 560        # the longest run so far took 68
MOST_DOLLARS_PER_RUN = "3"   # stops a session that loops; the dearest run so far cost 0.64

# What a session may do unasked. `auto` lets the harness judge the rest, because a refused `taskmd check`
# once made both arms of a test look alike (T-269 step 1).
TOOLS = ["Skill", "Read", "Glob", "Grep", "Write", "Edit", "Bash(taskmd:*)", "Bash(sh:*)", "Bash(ls:*)", "Bash(cat:*)",
         "PowerShell(taskmd:*)", "PowerShell(Get-ChildItem:*)", "PowerShell(Get-Content:*)"]


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def taskmd(plugin, project, verb):
    """Run the plugin copy's own command on the project: (exit code, output)."""
    done = subprocess.run([sys.executable, "-B", "-m", "taskmd", verb, "--root", project], cwd=os.path.join(plugin, SKILL),
                          capture_output=True, text=True, encoding="utf-8")
    return done.returncode, done.stdout + done.stderr


def conduct_rules(plugin):
    """The rules `adopt.md` tells a project to copy into its conventions, unquoted, as an adopter has them."""
    with open(os.path.join(plugin, SKILL, "adopt.md"), encoding="utf-8") as handle:
        quoted = re.findall(r"(?m)^> ?(.*)$", handle.read().split("## 4.", 1)[1].split("\n## ", 1)[0])
    if not quoted:
        raise ValueError("adopt.md section 4 holds no quoted rules, so a run would test a project no adopter has")
    return "\n".join(quoted).strip() + "\n"


def build(folder, plugin, tasks):
    """Copy the plugin and write the project; return ({file: text} of the tasks, plugin copy, project)."""
    if os.path.exists(folder):
        raise FileExistsError("%s exists; a run never writes over another" % folder)
    copy, project = os.path.join(folder, "plugin"), os.path.join(folder, "project")
    shutil.copytree(plugin, copy, ignore=shutil.ignore_patterns("__pycache__", ".in_use"))
    original = dict(tasks)
    for name, text in original.items():
        write(os.path.join(project, "tasks", name), text)
    write(os.path.join(project, "CLAUDE.md"),
          "# Garden open day\n\nTasks are Markdown files in `tasks/`, kept with taskmd.\n\n" + conduct_rules(copy))
    for verb in ("index", "check"):
        code, out = taskmd(copy, project, verb)
        if code:
            raise ValueError("the invented project does not pass `taskmd %s`: %s" % (verb, out))
    return original, copy, project


def excluded(project):
    """Every place above the project where Claude Code looks for instructions."""
    out, folder = [], os.path.abspath(project)
    while os.path.dirname(folder) != folder:
        folder = os.path.dirname(folder)
        base = folder.replace("\\", "/").rstrip("/")
        out += [base + "/" + name for name in ("CLAUDE.md", "CLAUDE.local.md", ".claude/CLAUDE.md", ".claude/rules/**")]
    return out


def start(folder, plugin, project, prompt, model):
    """One session. Its stream goes to the run's folder; the return value is how it ended."""
    command = ["claude", "-p", prompt, "--model", model, "--plugin-dir", plugin, "--setting-sources", "project",
               "--settings", json.dumps({"claudeMdExcludes": excluded(project)}), "--strict-mcp-config", "--output-format", "stream-json", "--verbose", "--permission-mode", "auto",
               "--max-budget-usd", MOST_DOLLARS_PER_RUN, "--allowedTools"] + TOOLS
    began = time.time()
    try:
        done = subprocess.run(command, cwd=project, stdin=subprocess.DEVNULL, capture_output=True, timeout=TIMEOUT_SECONDS)
        out, err, code = done.stdout, done.stderr, done.returncode
    except subprocess.TimeoutExpired as late:
        out, err, code = late.stdout or b"", b"stopped after %d seconds" % TIMEOUT_SECONDS, None
    for name, data in (("stream.jsonl", out), ("stderr.txt", err)):
        with open(os.path.join(folder, name), "wb") as handle:
            handle.write(data)
    return dict(exit=code, seconds=round(time.time() - began))


def records(stream):
    for line in stream.splitlines():
        try:
            yield json.loads(line)
        except ValueError:
            continue             # the CLI may print a plain line between records


def given(stream):
    """Paths of the instruction files the session was handed, from its own transcript, or None without one.

    The stream does not say it. The transcript does, in a format nobody promises. If that changes, this finds
    no file, and a run without the project's own file has no result: it errs on the side of saying so.
    """
    session = next((r.get("session_id") for r in records(stream) if r.get("subtype") == "init"), None)
    config = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(os.path.expanduser("~"), ".claude")
    found = glob.glob(os.path.join(glob.escape(config), "projects", "*", "%s.jsonl" % session)) if session else []
    if not found:
        return None
    with open(found[0], encoding="utf-8", errors="replace") as handle:
        parts = [r.get("attachment") for r in records(handle.read()) if r.get("type") == "attachment"]
    return [f["path"] for part in parts if part.get("type") == "instructions" for f in part.get("files", [])]


def wrongly_given(project, paths):
    """What is wrong with the instructions a session was given, or an empty string."""
    if paths is None:
        return "no transcript of the session was found, so what it was given is unknown"
    def same(path):
        return os.path.normcase(os.path.realpath(path))
    own = same(os.path.join(project, "CLAUDE.md"))
    others = [p for p in paths if same(p) != own]
    if others:
        return "the session was given instructions from outside the project: %s" % ", ".join(others) + (
            "" if len(others) < len(paths) else ", and it was not given the project's own CLAUDE.md")
    return "" if paths else "the session was not given the project's own CLAUDE.md"


def calls(stream):
    """(tool, what it was given) for every tool call, in order."""
    for record in records(stream):
        message = record.get("message")
        for part in (message.get("content") if isinstance(message, dict) and isinstance(message.get("content"), list) else []):
            if isinstance(part, dict) and part.get("type") == "tool_use":
                given = part.get("input") or {}
                yield part["name"], str(given.get("command") or given.get("file_path") or given.get("skill")
                                        or given.get("pattern") or "")


def loaded(plugin, stream):
    """{document: bytes} of the plugin's own text that reached the session, however it was opened.

    Counted by the lines that are in the stream, so a name in a listing is not a read and a search that
    printed a tenth of a file counts a tenth.
    """
    out, base = {}, os.path.join(plugin, SKILL)
    for folder, _, names in os.walk(base):
        for name in names:
            if not name.endswith(".md"):
                continue
            path = os.path.join(folder, name)
            with open(path, encoding="utf-8") as handle:
                text = handle.read()
            lines = [json.dumps(line, ensure_ascii=False)[1:-1] for line in text.splitlines() if len(line) > 60]
            share = sum(line in stream for line in lines) / float(len(lines) or 1)
            if share > 0.02:
                out[os.path.relpath(path, base).replace("\\", "/")] = int(round(share * len(text.encode("utf-8"))))
    return out


def summary(plugin, stream):
    """What the run cost and used, from its own records."""
    first = next((r for r in records(stream) if r.get("subtype") == "init"), {})
    last = next((r for r in reversed(list(records(stream))) if r.get("type") == "result"), {})
    made = list(calls(stream))
    verbs = [v for _, given in made for v in re.findall(r"(?:taskmd\S*|\$\w+)[\"']?\s+(context|list|index|check)\b", given)]
    return dict(model=first.get("model"), cli=first.get("claude_code_version"), finished=bool(last),
                dollars=last.get("total_cost_usd") or 0.0, refused=len(last.get("permission_denials") or []),
                skill_loaded=any(tool == "Skill" for tool, _ in made), commands=dict((v, verbs.count(v)) for v in sorted(set(verbs))),
                loaded=loaded(plugin, stream), answer=last.get("result") or "")
