import unittest

from research.naibbe_stateful_inverse import Path, _dedupe_paths


class TrigramContextTests(unittest.TestCase):
    def test_dedupe_keeps_distinct_two_character_contexts(self):
        state = (3, 2, 1)
        paths = [
            Path(-1.0, state, "abc", "bc"),
            Path(-2.0, state, "xbc", "bc"),
        ]
        kept = _dedupe_paths(paths, ("a", "b", "c"))
        self.assertEqual({p.context for p in kept}, {"bc"})
        self.assertEqual(len(kept), 1)

    def test_dedupe_does_not_merge_different_contexts(self):
        state = (3, 2, 1)
        paths = [
            Path(-1.0, state, "abc", "ab"),
            Path(-1.1, state, "xbc", "xb"),
        ]
        kept = _dedupe_paths(paths, ("a", "b", "c"))
        self.assertEqual({p.context for p in kept}, {"ab", "xb"})
        self.assertEqual(len(kept), 2)


if __name__ == "__main__":
    unittest.main()
