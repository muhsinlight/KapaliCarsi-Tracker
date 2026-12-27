import os
import unittest
from unittest.mock import Mock, patch

from scraper import scrape


def row(name, price, premium=False):
    item = Mock()
    item.attrib = {"class": "currency-list-row" if premium else ""}
    item.css.side_effect = [Mock(get=Mock(return_value=name)), Mock(get=Mock(return_value=price))]
    return item


class ScraperTest(unittest.TestCase):
    @patch.dict(os.environ, {}, clear=True)
    @patch("scraper.Fetcher.get")
    def test_missing_url_does_not_make_a_request(self, fetch):
        self.assertIsNone(scrape())
        fetch.assert_not_called()

    @patch.dict(os.environ, {"URL": "https://example.invalid"}, clear=True)
    @patch("scraper.Fetcher.get")
    def test_prefers_premium_rows_and_trims_values(self, fetch):
        fetch.return_value.css.return_value = [
            row(" Dolar ", " 30 "),
            row("Dolar", "31", premium=True),
            row("Dolar", "32"),
            row("Euro", "33"),
        ]
        self.assertEqual(scrape(), [
            {"isim": "Dolar", "fiyat": "31"},
            {"isim": "Euro", "fiyat": "33"},
        ])


if __name__ == "__main__":
    unittest.main()
