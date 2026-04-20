"""Test that the compat.b() helper preserves raw byte values and that
decoding bytes containing UTF-8 encoded JSON works correctly."""
import simplejson as json
from simplejson.compat import b


class TestBytesCompat:
    def test_b_helper_preserves_raw_byte_values(self):
        """b() must map each character to its ordinal byte value (latin-1
        semantics) so that hand-written byte sequences round-trip correctly."""
        # The Euro sign U+20AC is encoded in UTF-8 as the three bytes
        # 0xE2 0x82 0xAC.  b() should produce exactly those bytes.
        raw = b('\xe2\x82\xac')
        assert raw == bytes([0xe2, 0x82, 0xac]), (
            "b() did not preserve raw byte values: got %r" % raw
        )

    def test_bytes_decode_euro_sign(self):
        """Decoding a UTF-8 byte string containing a JSON-encoded Euro sign
        must produce the correct character."""
        data = b('"\xe2\x82\xac"')
        result = json.JSONDecoder().decode(data)
        assert result == '\u20ac', (
            "Expected Euro sign U+20AC, got %r" % result
        )
