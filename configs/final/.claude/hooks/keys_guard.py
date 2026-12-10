#!/usr/bin/env python3
"""PreToolUse guard: keep keys/ away from the main conversation.

Claude Code sends the tool call as JSON on stdin. A call made inside a subagent carries
agent_type (the subagent's name); the main conversation's calls do not. Only the agents in
ALLOWED may touch keys/. Exit 2 blocks the call and shows stderr to the model; exit 0 allows it.
Any input this script cannot read is blocked on purpose, and settings.json sets onFailure: block.
"""
import json
import os
import re
import sys

ALLOWED = {"grader", "grade-reviewer"}  # subagents that may read keys/

# "keys" as a path segment: keys/..., ./keys, /abs/keys/..., keys\..., or a bare "keys" word.
KEYS_SEGMENT = re.compile(r"(^|[\s/\\'\"=:(<>|;&*])keys([/\\\s'\"*)|;&]|$)")


def block(msg):
    sys.stderr.write(msg + "\n")
    sys.exit(2)


def inside(path, root):
    """True when path, resolved against root, is keys/ or inside it."""
    full = os.path.realpath(os.path.join(root, os.path.expanduser(path)))
    keys = os.path.realpath(os.path.join(root, "keys"))
    return full == keys or full.startswith(keys + os.sep)


def contains_keys(path, root):
    """True when searching path would reach into keys/ (path is keys/ or one of its ancestors)."""
    full = os.path.realpath(os.path.join(root, os.path.expanduser(path or ".")))
    keys = os.path.realpath(os.path.join(root, "keys"))
    return keys == full or keys.startswith(full.rstrip(os.sep) + os.sep)


def main():
    try:
        data = json.loads(sys.stdin.read())
        tool = data.get("tool_name", "")
        args = data.get("tool_input") or {}
        agent = data.get("agent_type")
        root = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()
    except Exception:
        block("keys guard: could not read the tool call, so it is blocked.")

    if agent in ALLOWED:
        sys.exit(0)

    msg = ("keys guard: answer keys in keys/ are off limits here. Only the grader subagent "
           "reads them; do not try another way to reach them.")

    if tool == "Read":
        if inside(args.get("file_path", ""), root):
            block(msg)
    elif tool == "Grep":
        # Grep prints matching lines, so any search whose folder holds keys/ could show a key.
        if KEYS_SEGMENT.search(str(args.get("glob", ""))) or contains_keys(args.get("path"), root):
            block(msg + " A search over a folder that holds keys/ would reach the keys; "
                        "search a specific folder such as lessons/ or quizzes/ instead.")
    elif tool == "Glob":
        if KEYS_SEGMENT.search(str(args.get("pattern", ""))) or inside(args.get("path") or ".", root):
            block(msg)
    elif tool in ("Bash", "PowerShell"):
        cmd = str(args.get("command", ""))
        if KEYS_SEGMENT.search(cmd) or os.path.realpath(os.path.join(root, "keys")) in cmd:
            block(msg)
    sys.exit(0)


if __name__ == "__main__":
    main()
