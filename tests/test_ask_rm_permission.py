import json
import subprocess
import sys
import unittest
from pathlib import Path


HOOK = Path(__file__).parents[1] / "scripts" / "hooks" / "ask-rm-permission.py"


class AskRmPermissionTests(unittest.TestCase):
    def run_hook(self, payload):
        result = subprocess.run(
            [sys.executable, str(HOOK)],
            input=json.dumps(payload),
            capture_output=True,
            check=True,
            text=True,
        )
        return json.loads(result.stdout) if result.stdout else None

    def test_copilot_command_requests_approval_at_top_level(self):
        response = self.run_hook(
            {
                "toolName": "bash",
                "toolArgs": {"command": "rm -f temporary.txt"},
            }
        )

        self.assertEqual(response["permissionDecision"], "ask")
        self.assertIn("permissionDecisionReason", response)
        self.assertNotIn("hookSpecificOutput", response)

    def test_safe_command_does_not_request_approval(self):
        response = self.run_hook(
            {
                "toolName": "bash",
                "toolArgs": {"command": "printf 'hello\\n'"},
            }
        )

        self.assertIsNone(response)

    def test_vscode_compatible_payload_requests_approval(self):
        response = self.run_hook(
            {
                "tool_name": "Bash",
                "tool_input": {"command": "rm -f temporary.txt"},
            }
        )

        self.assertEqual(response["permissionDecision"], "ask")


if __name__ == "__main__":
    unittest.main()
