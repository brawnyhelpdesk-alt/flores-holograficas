import tempfile
import unittest
from pathlib import Path

from cryptography.exceptions import InvalidTag
from build import build, decrypt, encrypt, make_bundle, SPECIES

class BuildTests(unittest.TestCase):
    def test_four_species_and_fallbacks(self):
        bundle = make_bundle("Tu persona especial")
        self.assertEqual(tuple(bundle), SPECIES)
        for variants in bundle.values():
            self.assertEqual(set(variants), {"webgl", "canvas"})
            for html in variants.values():
                self.assertIn('"Tu persona especial"', html)
                self.assertIn("/*__NAME_STATE__*/", html)
                self.assertNotIn("__GIFT_LABEL_JS__", html)
    def test_user_text_is_escaped(self):
        bundle = make_bundle('Ángela "</script>')
        html = bundle["rose"]["webgl"]
        self.assertIn(r'\u00c1ngela \"\u003c/script\u003e', html)
        self.assertNotIn('Ángela "</script>', html)
    def test_encryption_and_wrong_password(self):
        bundle = make_bundle("Prueba")
        secret = "test-only-phrase-2027"
        first = encrypt(bundle, secret)
        second = encrypt(bundle, secret)
        self.assertNotEqual(first, second)
        self.assertEqual(decrypt(first, secret), bundle)
        with self.assertRaises(InvalidTag):
            decrypt(first, "not-the-same-key")
    def test_complete_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = build("Prueba", "test-only-phrase-2027", Path(tmp))
            self.assertEqual({p.name for p in out.iterdir()}, {"index.html", "gift.bin", "_headers", "gift-type.ttf", "font-license.txt"})
            self.assertNotIn(b"test-only-phrase-2027", (out/"gift.bin").read_bytes())
            self.assertIn("Wilson Brawny", (out/"index.html").read_text())

if __name__ == "__main__":
    unittest.main()
