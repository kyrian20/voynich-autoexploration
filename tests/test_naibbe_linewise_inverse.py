"""Regression tests for line-local Naibbe deck resets."""

from research import naibbe_stateful_inverse as inverse


def test_decode_lines_resets_by_call_and_preserves_blank_lines(monkeypatch):
    calls = []

    def fake_decode_stream(line, glyph_map, **kwargs):
        calls.append((line, dict(kwargs["initial"]), kwargs["retry_cap"]))
        return inverse.Path(0.0, tuple(kwargs["initial"].values()), line, "")

    monkeypatch.setattr(inverse, "decode_stream", fake_decode_stream)
    initial = {"alpha": 2, "beta": 1}
    result = inverse.decode_lines(
        ["cipher line one\n", "\n", "cipher line two\n"],
        {}, initial=initial, retry_cap=7, beam_width=16,
    )

    assert len(result) == 3
    assert result[0] is not None and result[0].text == "cipher line one\n"
    assert result[1] is None
    assert result[2] is not None and result[2].text == "cipher line two\n"
    assert [call[0] for call in calls] == ["cipher line one\n", "cipher line two\n"]
    assert all(call[1] == initial for call in calls)
    assert all(call[2] == 7 for call in calls)


def test_decode_lines_does_not_flatten_adjacent_lines(monkeypatch):
    seen = []
    monkeypatch.setattr(inverse, "decode_stream", lambda line, *args, **kwargs: seen.append(line) or None)
    inverse.decode_lines(["abc\n", "def\n"], {})
    assert seen == ["abc\n", "def\n"]
