import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from streamlit.testing.v1 import AppTest
import market_service


class AppTests(unittest.TestCase):
    def test_dashboard(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(market_service, "DB", Path(directory) / "test.db"):
            app = AppTest.from_file("app.py").run(timeout=30)
            self.assertEqual(len(app.exception), 0)
