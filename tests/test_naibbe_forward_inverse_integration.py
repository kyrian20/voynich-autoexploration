"""Real-forward integration check for the pinned Naibbe v2 encoder and inverse.

This deliberately forces one rejected bigram attempt followed by a uniquely
decodable accepted attempt. The forward implementation itself is imported from
the vendored, pinned source; only its deck order and respacing random draw are
controlled so the latent path is known.
"""
import csv
import importlib.util
import pathlib
import sys
import types
import unittest
from unittest.mock import patch

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "research"))

from naibbe_stateful_inverse import DEFAULT_DECK, build_catalog, decode_stream, load_glyph_map


def load_pinned_forward():
    table_path = ROOT / "research/vendor/naibbe-tables-5145f526.csv"

    class Frame(dict):
        pass

    def read_csv(_path):
        with table_path.open(encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
        return Frame({
            "code": [row["code"] for row in rows],
            "glyphs": [row["glyphs"] for row in rows],
        })

    # The upstream file uses pandas only to read this two-column CSV. A tiny
    # compatible reader avoids adding an unrelated pandas dependency to CI.
    fake_pandas = types.SimpleNamespace(read_csv=read_csv)
    old = sys.modules.get("pandas")
    sys.modules["pandas"] = fake_pandas
    try:
        path = ROOT / "research/vendor/naibbe-v2-5145f526.py"
        spec = importlib.util.spec_from_file_location("pinned_naibbe_forward", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    finally:
        if old is None:
            sys.modules.pop("pandas", None)
        else:
            sys.modules["pandas"] = old


class ForwardInverseIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.forward = load_pinned_forward()
        cls.glyph_map = load_glyph_map(
            ROOT / "research/vendor/naibbe-tables-5145f526.csv"
        )
        cls.unigrams, cls.accepted, cls.rejected, cls.unigram_glyphs, _ = (
            build_catalog(cls.glyph_map)
        )

    def test_pinned_forward_rejects_once_then_inverse_recovers_letters(self):
        # Select a real pinned bigram whose glyph cannot also be split into
        # two unigram glyphs, so this test isolates the retry path.
        eligible = []
        for pair, rejected_pairs in self.rejected.items():
            if not rejected_pairs:
                continue
            for candidate_glyph, item in self.accepted.items():
                if item.first_letter != pair[0] or item.second_letter != pair[1]:
                    continue
                if any(
                    candidate_glyph[:i] in self.unigram_glyphs
                    and candidate_glyph[i:] in self.unigram_glyphs
                    for i in range(1, len(candidate_glyph))
                ):
                    continue
                eligible.append((pair, candidate_glyph, item, next(iter(rejected_pairs))))
        self.assertTrue(eligible, "pinned catalogue must contain a pair with both rejected and accepted class paths")
        plaintext, glyph, candidate, rejected_pair = eligible[0]

        # Construct a physical 78-card deck with the exact upstream class
        # multiplicities. The first pair is rejected; the second is accepted.
        deck = [rejected_pair[0], rejected_pair[1],
                candidate.first_table, candidate.second_table]
        remaining = dict(DEFAULT_DECK)
        for table in deck:
            remaining[table] -= 1
            self.assertGreaterEqual(remaining[table], 0)
        for table, count in remaining.items():
            deck.extend([table] * count)
        self.assertEqual(len(deck), 78)
        self.assertEqual({name: deck.count(name) for name in DEFAULT_DECK}, DEFAULT_DECK)

        self.forward.ambiguity_retries = 0
        with patch.object(self.forward.random, "random", return_value=0.99), \
             patch.object(self.forward, "create_card_deck", return_value=deck.copy()):
            emitted = self.forward.encrypt_naibbe(
                plaintext, self.forward.naibbe_tables,
                self.forward.placeholder_to_glyph, use_78=True,
            )

        self.assertEqual(emitted, [glyph])
        self.assertEqual(self.forward.ambiguity_retries, 1)

        decoded = decode_stream(
            "".join(emitted), self.glyph_map,
            initial=DEFAULT_DECK, retry_cap=1, beam_width=4096,
        )
        self.assertIsNotNone(decoded)
        self.assertEqual(decoded.text, plaintext)
        self.assertEqual(decoded.glyph_tokens, (glyph,))


if __name__ == "__main__":
    unittest.main(verbosity=2)
