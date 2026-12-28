import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class ConfigWriterTests(unittest.TestCase):
    def invoke(self, directory):
        return subprocess.run(
            [sys.executable, "-m", "minimax_mcp", "--config-path", str(directory)],
            env={**os.environ, "MINIMAX_API_KEY": "unused-test-value"},
            capture_output=True,
        )

    def test_existing_settings_and_other_servers_survive(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "claude_desktop_config.json"
            settings = {"theme": "dark", "mcpServers": {"local": {"command": "other"}}}
            path.write_text(json.dumps(settings), encoding="utf-8")
            result = self.invoke(directory)
            self.assertEqual(result.returncode, 0)
            saved = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(saved["theme"], "dark")
            self.assertEqual(saved["mcpServers"]["local"], {"command": "other"})
            self.assertIn("Minimax", saved["mcpServers"])

    def test_malformed_configuration_is_left_untouched(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "claude_desktop_config.json"
            for invalid in ("{", "[]", '{"mcpServers": []}'):
                path.write_text(invalid, encoding="utf-8")
                self.assertNotEqual(self.invoke(directory).returncode, 0)
                self.assertEqual(path.read_text(encoding="utf-8"), invalid)
