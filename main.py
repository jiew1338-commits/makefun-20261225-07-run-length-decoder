#!/usr/bin/env python3
"""Run-length decoder entry.

Reads one run-length-encoded string from stdin and writes the decoded
string to stdout. Each run is an optional decimal count followed by a
single character: the character is repeated ``count`` times, or once
when no count is given. For example ``3a2b`` decodes to ``aaabb`` and
``12x`` decodes to twelve ``x`` characters. Surrounding whitespace on
the input is ignored, matching the original behaviour.
"""

import re
import sys

_RUN = re.compile(r"(\d*)(.)", flags=re.S)


def decode(data: str) -> str:
    """Decode a run-length-encoded string.

    >>> decode("3a2b")
    'aaabb'
    >>> decode("abc")
    'abc'
    >>> decode("")
    ''
    """
    if not isinstance(data, str):
        raise TypeError("decode() expects a string")
    parts = _RUN.findall(data.strip())
    return "".join(ch * (int(n) if n else 1) for n, ch in parts)


def main() -> int:
    data = sys.stdin.read()
    sys.stdout.write(decode(data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
