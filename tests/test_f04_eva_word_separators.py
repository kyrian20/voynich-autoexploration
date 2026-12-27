import unittest

from scripts.f04_barrier_continuity_audit import tokenize_segments


class F04EVAWordSeparatorTests(unittest.TestCase):
    def test_full_stop_is_word_separator_not_barrier(self):
        body = "fachys.ykal.ar.ataiin.shol.shory.[cth:oto]res.y.kor.sholdy<!@254;>"
        self.assertEqual(
            tokenize_segments(body),
            [[5, 4, 2, 6, 4, 5], [3, 1, 3, 6]],
        )

    def test_comma_is_a_hard_uncertain_space_barrier(self):
        self.assertEqual(tokenize_segments("a.b,c.d"), [[1, 1], [1, 1]])

    def test_drawing_space_is_a_hard_barrier(self):
        self.assertEqual(tokenize_segments("abc.def<->ghi.jkl"), [[3, 3], [3, 3]])

    def test_annotations_do_not_become_tokens_or_join_neighbors(self):
        self.assertEqual(tokenize_segments("abc<!note;>def.ghi"), [[3], [3, 3]])


if __name__ == "__main__":
    unittest.main()
