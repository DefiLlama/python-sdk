import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

from defillama_sdk import DefiLlama


class PercentageChangeTest(unittest.TestCase):
    def test_look_forward_query(self):
        for extra, expected in (
            ({"lookForward": True}, "true"),
            ({"lookForward": False}, "false"),
            ({}, None),
            ({"lookForward": None}, None),
        ):
            with self.subTest(extra=extra):
                coins = ["coingecko:bitcoin", "coingecko:ethereum"]
                options = {"timestamp": 1704067200, "period": "24h", **extra}
                with patch("requests.Session.send") as send:
                    send.return_value.json.return_value = {"coins": {}}
                    DefiLlama().prices.getPercentageChange(coins, options)

                send.assert_called_once()
                url = urlsplit(send.call_args.args[0].url)
                self.assertEqual(url.path, "/percentage/coingecko:bitcoin,coingecko:ethereum")
                query = {"timestamp": ["1704067200"], "period": ["24h"]}
                if expected is not None:
                    query["lookForward"] = [expected]
                self.assertEqual(parse_qs(url.query, keep_blank_values=True), query)
