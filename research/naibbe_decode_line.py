"""Line-level decoding helper for respaced Naibbe ciphertext.

Surviving spaces separate emitted glyph tokens, not plaintext words.
The language-model context must remain continuous across those separators.
"""
def decode_line(ciphertext, decode_span, mode, rng=None):
    glyph_stream = "".join(ciphertext.split())
    if not glyph_stream:
        return ""
    return decode_span(glyph_stream, mode, rng) or ""
