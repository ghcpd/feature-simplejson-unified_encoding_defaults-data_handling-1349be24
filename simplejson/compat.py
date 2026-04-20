"""Python 3 compatibility shims
"""
import sys

# Library-wide default encoding, used by coercion utilities below.
DEFAULT_ENCODING = 'utf-8'

if sys.version_info[0] < 3:
    PY3 = False
    def b(s):
        return s
    try:
        from cStringIO import StringIO
    except ImportError:
        from StringIO import StringIO
    BytesIO = StringIO
    text_type = unicode
    binary_type = str
    string_types = (basestring,)
    integer_types = (int, long)
    unichr = unichr
    reload_module = reload
    bytes_types = (str,)
else:
    PY3 = True
    from importlib import reload as reload_module
    def b(s):
        # Preserve a 1:1 mapping from code points 0-255 to bytes.
        return bytes(s, 'latin-1')
    from io import StringIO, BytesIO
    text_type = str
    binary_type = bytes
    string_types = (str,)
    integer_types = (int,)
    unichr = chr
    bytes_types = (bytes, bytearray, memoryview)

long_type = integer_types[-1]


def ensure_text(s, encoding=None):
    """Coerce a bytes-like object to text (str on Py3, unicode on Py2).

    If *s* is already the appropriate text type it is returned unchanged.
    If *s* is a bytes-like object it is decoded using *encoding*
    (defaulting to DEFAULT_ENCODING).
    """
    if encoding is None:
        encoding = DEFAULT_ENCODING
    if isinstance(s, text_type):
        return s
    if PY3 and isinstance(s, (bytes, bytearray, memoryview)):
        return memoryview(s).tobytes().decode(encoding)
    if isinstance(s, (bytes, bytearray)):
        return s.decode(encoding)
    raise TypeError(
        "expected str or bytes-like object, got %s" % type(s).__name__
    )
