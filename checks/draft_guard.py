"""Offline checks only. Never contacts Etsy or grants write access."""
import unittest


def price_ok(manifest):
    return (type(manifest) is dict
            and all(type(manifest.get(k)) is int for k in ("price_cents", "effective_cents"))
            and 1000 <= manifest["effective_cents"] <= manifest["price_cents"])


def eligible(manifest):
    required = {"shop_id", "state", "currency", "price_cents", "effective_cents",
                "rights_checked", "qa_passed", "write_authorized"}
    if type(manifest) is not dict or set(manifest) != required:
        return False
    return (manifest["shop_id"] == "69616460"
            and manifest["state"] == "draft"
            and manifest["currency"] == "USD"
            and price_ok(manifest)
            and all(manifest[k] is True for k in
                    ("rights_checked", "qa_passed", "write_authorized")))


class Guard(unittest.TestCase):
    base = dict(shop_id="69616460", state="draft", currency="USD", price_cents=1299,
                effective_cents=1000, rights_checked=True, qa_passed=True,
                write_authorized=True)

    def test_floor(self):
        self.assertTrue(eligible(self.base))

    def test_rejections(self):
        for change in (dict(state="active"), dict(shop_id="other"), dict(currency="GBP"),
                       dict(effective_cents=999), dict(price_cents=999), dict(activate=True),
                       dict(qa_passed=False), dict(write_authorized=False),
                       dict(rights_checked=False), dict(price_cents="1200")):
            with self.subTest(change=change):
                self.assertFalse(eligible({**self.base, **change}))

    def test_missing(self):
        self.assertFalse(eligible({}))


if __name__ == "__main__":
    unittest.main()
