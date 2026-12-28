import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "research"))
from naibbe_decode_line import decode_line


class DecodeLineTests(unittest.TestCase):
    def test_context_is_continuous_across_surviving_separators(self):
        calls = []
        def fake_decode(span, mode, rng):
            calls.append((span, mode, rng))
            return "decoded"
        sentinel = object()
        result = decode_line("ab cd\tef", fake_decode, "language", sentinel)
        self.assertEqual(result, "decoded")
        self.assertEqual(calls, [("abcdef", "language", sentinel)])

    def test_empty_line_does_not_call_decoder(self):
        calls = []
        def fake_decode(*args):
            calls.append(args)
            return "unexpected"
        self.assertEqual(decode_line("  \t ", fake_decode, "uniform"), "")
        self.assertEqual(calls, [])


if __name__ == "__main__":
    unittest.main()
