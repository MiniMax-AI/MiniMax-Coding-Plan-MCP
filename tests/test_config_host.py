import os
import unittest
from unittest.mock import patch

from minimax_mcp.__main__ import generate_config


class ConfigHostTests(unittest.TestCase):
    def test_config_respects_the_selected_region(self):
        for host in ("https://api.minimax.io", "https://api.minimaxi.com"):
            with self.subTest(host=host), patch.dict(os.environ, MINIMAX_API_HOST=host):
                server = generate_config("unused")["mcpServers"]["Minimax"]
                self.assertEqual(server["env"]["MINIMAX_API_HOST"], host)

    def test_unset_host_keeps_previous_default(self):
        with patch.dict(os.environ, clear=True):
            server = generate_config("unused")["mcpServers"]["Minimax"]
            self.assertEqual(server["env"]["MINIMAX_API_HOST"], "https://api.minimax.chat")
