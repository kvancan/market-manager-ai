import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import market_service as market


class MarketTests(unittest.TestCase):
    def test_sale_and_stock_limit(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(market, "DB", Path(directory) / "test.db"):
            market.seed()
            product = next(p for p in market.products() if p["name"] == "Süt")
            self.assertEqual(market.sell(product["id"], 2), 76)
            with self.assertRaises(ValueError):
                market.sell(product["id"], 1000)
            self.assertEqual(next(p for p in market.products() if p["id"] == product["id"])["stock"], 22)
            self.assertEqual(len(market.sales()), 1)
