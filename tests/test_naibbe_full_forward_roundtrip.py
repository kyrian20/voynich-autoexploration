"""Forward-channel round-trip test for the pinned upstream Naibbe v2 encoder.

This tests the real 78-card encoder with fixed plaintext chunk boundaries. It does
not test blind key recovery or claim a Voynich decipherment.
"""
import importlib.util
import pathlib
import random
import unittest
from unittest.mock import patch

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "research/vendor/naibbe-v2-5145f526.py"
spec = importlib.util.spec_from_file_location("naibbe_v2_pinned_roundtrip", SRC)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class TestPinnedNaibbeForwardRoundTrip(unittest.TestCase):
    def test_78_card_deck_composition(self):
        deck = mod.create_card_deck(use_78=True)
        self.assertEqual(len(deck), 78)
        self.assertEqual({name: deck.count(name) for name in mod.TABLES},
                         mod.CARD_WEIGHTS[True])

    def test_fixed_chunk_forward_round_trip(self):
        chunks = ["a", "bc", "de", "f"]
        random.seed(20261223)
        with patch.object(mod, "respace_plaintext", return_value=chunks):
            emitted = mod.encrypt_naibbe(
                "ignored", mod.naibbe_tables, mod.placeholder_to_glyph,
                use_78=True
            )

        self.assertEqual(len(emitted), len(chunks))
        glyph_to_unigram_letters = {}
        for code, glyph in mod.placeholder_to_glyph.items():
            if code.startswith("unigram_"):
                letter = code.rsplit("_", 1)[1]
                glyph_to_unigram_letters.setdefault(glyph, set()).add(letter)

        recovered = []
        for token in emitted:
            if token in mod.unigram_glyphs:
                letters = glyph_to_unigram_letters[token]
                self.assertEqual(len(letters), 1, "unigram glyph must identify one letter")
                recovered.append(next(iter(letters)))
            else:
                pairs = mod.bigram_catalog.get(token, set())
                self.assertEqual(len(pairs), 1, "emitted bigram must have a unique split")
                prefix_code, suffix_code = next(iter(pairs))
                recovered.append(prefix_code.rsplit("_", 1)[1] +
                                 suffix_code.rsplit("_", 1)[1])

        self.assertEqual("".join(recovered), "".join(chunks))


if __name__ == "__main__":
    unittest.main(verbosity=2)
