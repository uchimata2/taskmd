"""Which version is this, and which copy: the answer to `taskmd --version`.

A plugin cache keeps every version it installed, so the folder matters as much as the number. The number
has one home, the plugin's manifest, and is read from there each time.
"""

import json
import os

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(".claude-plugin", "plugin.json")


def describe(skill=SKILL):
    """One line: the version, and the skill folder that answered."""
    return "taskmd %s  %s" % (number(skill) or "(version not known: this copy has no plugin manifest)", skill)


def number(skill):
    """The version in the manifest two folders above the skill, or None.

    A copied skill has no manifest. If it was copied into another plugin, that one's manifest stands
    there, so the name is checked: a wrong number would be worse than none.
    """
    path = os.path.join(os.path.dirname(os.path.dirname(skill)), MANIFEST)
    try:
        with open(path, encoding="utf-8") as handle:
            manifest = json.load(handle)
    except (OSError, ValueError):
        return None
    if not isinstance(manifest, dict) or manifest.get("name") != "taskmd":
        return None
    return manifest.get("version")
