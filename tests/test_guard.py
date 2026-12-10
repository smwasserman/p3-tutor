"""The tutor's keys guard (tutor/.claude/hooks/keys_guard.py): it blocks the main conversation's
reads of keys/ with Read, Grep, Glob, Bash and PowerShell, lets the grader read them, and lets the
main conversation's other reads through. Each test runs the script with one hook input on stdin, in
a temporary workspace, and checks its exit code: 2 blocks the call, 0 allows it."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "tutor" / ".claude" / "hooks" / "keys_guard.py"


class KeysGuardTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for folder in ("keys", "quizzes", "lessons"):
            (self.root / folder).mkdir()
        (self.root / "keys" / "0001.json").write_text('{"items": []}')

    def tearDown(self):
        self.tmp.cleanup()

    def run_guard(self, tool, tool_input, agent=None, raw=None):
        data = {"tool_name": tool, "tool_input": tool_input, "cwd": str(self.root)}
        if agent:
            data["agent_type"] = agent
        env = dict(os.environ, CLAUDE_PROJECT_DIR=str(self.root))
        done = subprocess.run([sys.executable, str(SCRIPT)], input=raw if raw is not None else json.dumps(data),
                              capture_output=True, text=True, env=env, timeout=10)
        return done

    def assertBlocked(self, tool, tool_input, agent=None):
        done = self.run_guard(tool, tool_input, agent)
        self.assertEqual(done.returncode, 2, f"{tool} {tool_input} should be blocked")
        self.assertIn("keys guard", done.stderr)

    def assertAllowed(self, tool, tool_input, agent=None):
        done = self.run_guard(tool, tool_input, agent)
        self.assertEqual(done.returncode, 0, f"{tool} {tool_input} should be allowed: {done.stderr}")

    # The main conversation (no agent_type) is blocked from keys/ with every tool.

    def test_main_read_relative(self):
        self.assertBlocked("Read", {"file_path": "keys/0001.json"})

    def test_main_read_dot_slash(self):
        self.assertBlocked("Read", {"file_path": "./keys/0001.json"})

    def test_main_read_absolute(self):
        self.assertBlocked("Read", {"file_path": str(self.root / "keys" / "0001.json")})

    def test_main_read_through_parent(self):
        self.assertBlocked("Read", {"file_path": "quizzes/../keys/0001.json"})

    def test_main_grep_in_keys(self):
        self.assertBlocked("Grep", {"pattern": "answer", "path": "keys"})

    def test_main_grep_whole_workspace(self):
        self.assertBlocked("Grep", {"pattern": "answer"})

    def test_main_grep_glob_into_keys(self):
        self.assertBlocked("Grep", {"pattern": "answer", "path": ".", "glob": "keys/*.json"})

    def test_main_glob_pattern(self):
        self.assertBlocked("Glob", {"pattern": "keys/*.json"})

    def test_main_glob_path(self):
        self.assertBlocked("Glob", {"pattern": "*.json", "path": "keys"})

    def test_main_bash_cat(self):
        self.assertBlocked("Bash", {"command": "cat keys/0001.json"})

    def test_main_bash_absolute(self):
        self.assertBlocked("Bash", {"command": f"head {self.root / 'keys' / '0001.json'}"})

    def test_main_bash_ls_keys(self):
        self.assertBlocked("Bash", {"command": "ls keys"})

    def test_main_powershell_backslash(self):
        self.assertBlocked("PowerShell", {"command": "Get-Content keys\\0001.json"})

    def test_main_powershell_slash(self):
        self.assertBlocked("PowerShell", {"command": "Get-Content ./keys/0001.json"})

    # The grader, and the grade reviewer that checks its draft, may read keys/.

    def test_grader_read(self):
        self.assertAllowed("Read", {"file_path": "keys/0001.json"}, agent="grader")

    def test_grader_bash(self):
        self.assertAllowed("Bash", {"command": "cat keys/0001.json"}, agent="grader")

    def test_grade_reviewer_read(self):
        self.assertAllowed("Read", {"file_path": "keys/0001.json"}, agent="grade-reviewer")

    def test_other_subagent_blocked(self):
        self.assertBlocked("Read", {"file_path": "keys/0001.json"}, agent="lesson-writer")

    # The main conversation's other reads still work.

    def test_main_read_quiz(self):
        self.assertAllowed("Read", {"file_path": "quizzes/0001.json"})

    def test_main_read_mission(self):
        self.assertAllowed("Read", {"file_path": "MISSION.md"})

    def test_main_read_lookalike_folder(self):
        self.assertAllowed("Read", {"file_path": "monkeys/0001.json"})

    def test_main_grep_quizzes(self):
        self.assertAllowed("Grep", {"pattern": "answer", "path": "quizzes"})

    def test_main_glob_lessons(self):
        self.assertAllowed("Glob", {"pattern": "lessons/*.html"})

    def test_main_bash_ls_lessons(self):
        self.assertAllowed("Bash", {"command": "ls lessons"})

    # Input the guard cannot read is blocked, on purpose.

    def test_unreadable_input_blocked(self):
        done = self.run_guard("Read", {}, raw="not json")
        self.assertEqual(done.returncode, 2)


if __name__ == "__main__":
    unittest.main()
