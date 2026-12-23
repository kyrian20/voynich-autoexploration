"""Exercise the pinned Naibbe v2 encoder's real random respacing path.

The inverse below is an oracle over emitted token boundaries and the pinned
mapping catalogue. It verifies forward-channel integrity only; it is not a
blind decipherment or a test of ciphertext-space recovery.
"""
import random
import unittest
from unittest.mock import patch

from test_naibbe_full_forward_roundtrip import mod


def decode_emitted_tokens(tokens):
    unigram_reverse = {}
    for code, glyph in mod.placeholder_to_glyph.items():
        if code.startswith("unigram_"):
            letter = code.rsplit("_", 1)[1]
            unigram_reverse.setdefault(glyph, set()).add(letter)

    recovered = []
    for token in tokens:
        if token in mod.unigram_glyphs:
            letters = unigram_reverse[token]
            if len(letters) != 1:
                raise AssertionError(f"ambiguous unigram glyph: {token!r}")
            recovered.append(next(iter(letters)))
        else:
            if token.startswith(("unigram_", "prefix_", "suffix_")):
                raise AssertionError(
                    f"unmapped placeholder emitted; input was not normalized: {token!r}"
                )
            pairs = mod.bigram_catalog.get(token, set())
            if len(pairs) != 1:
                raise AssertionError(f"ambiguous or unknown bigram token: {token!r}")
            prefix_code, suffix_code = next(iter(pairs))
            recovered.append(prefix_code.rsplit("_", 1)[1] +
                             suffix_code.rsplit("_", 1)[1])
    return recovered


class TestPinnedNaibbeActualRespacing(unittest.TestCase):
    def test_real_random_respacing_and_deck_recycling(self):
        # Apply the pinned encoder's own normalization first. In particular,
        # J->I, K->C and W->UU; these letters have no direct table entries.
        raw_plaintext = "thequickbrownfoxjumpsoverthelazydog" * 24
        plaintext = mod.clean_line(raw_plaintext)
        self.assertGreater(len(plaintext), 3 * 78)
        self.assertTrue(set(plaintext).issubset(set(mod.ALPHABET)))

        for seed in (19, 2706, 20261223, 8675309):
            with self.subTest(seed=seed):
                random.seed(seed)
                captured_chunks = []
                real_respace = mod.respace_plaintext

                def capture_actual_respacing(text, pre_plaintext_file=None):
                    chunks = real_respace(text, pre_plaintext_file)
                    captured_chunks.extend(chunks)
                    return chunks

                with patch.object(mod, "respace_plaintext",
                                  side_effect=capture_actual_respacing):
                    emitted = mod.encrypt_naibbe(
                        plaintext, mod.naibbe_tables,
                        mod.placeholder_to_glyph, use_78=True
                    )

                self.assertEqual(len(emitted), len(captured_chunks))
                self.assertFalse(any(
                    token.startswith(("unigram_", "prefix_", "suffix_"))
                    for token in emitted
                ))
                decoded_chunks = decode_emitted_tokens(emitted)
                self.assertEqual(decoded_chunks, captured_chunks)
                self.assertEqual("".join(decoded_chunks), plaintext)
                self.assertEqual("".join(captured_chunks), plaintext)
                self.assertTrue(all(len(chunk) in (1, 2)
                                    for chunk in captured_chunks))
                self.assertTrue(any(len(chunk) == 1
                                    for chunk in captured_chunks))
                self.assertTrue(any(len(chunk) == 2
                                    for chunk in captured_chunks))


if __name__ == "__main__":
    unittest.main(verbosity=2)
